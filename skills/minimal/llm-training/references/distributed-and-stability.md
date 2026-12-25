# Distributed Stability, Exact Resume, and Shared-Node Hygiene

## Parallelism and Activation Memory

- **FSDP2 (`fully_shard` + `DTensor`) vs. ZeRO-2/3 vs. Megatron-Core:** Prefer ZeRO-2 when model weights fit per GPU (lower communication than ZeRO-3); prefer FSDP2 over legacy FSDP1 for cleaner per-parameter sharding, LoRA composability, and DCP checkpoints; add intra-node NVLink TP/SP/CP (and EP for MoE) when single-layer weights or long contexts exceed one GPU.
- **Activation checkpointing:** Use **selective activation checkpointing** (recomputing attention / SwiGLU projections) before full checkpointing—typically recovers most VRAM at a fraction of the compute overhead.
- **Kernel dispatch verification:** Profile 5 steps and verify FlashAttention / SDPA flash backend actually dispatches rather than silently falling back to eager $O(L^2)$ attention (watch especially on newer GPU architectures such as Blackwell `sm_100/120` where older FA2/FA3 or FP8 wheels may fall back or fail).

## Numerical Stability

- **Attention and logit spike prevention** (OLMo 2, 2025): `QK-Norm` (RMSNorm on $Q, K$ before attention softmax), `z-loss` (`1e-4 * log^2(Z)`), and filtering repetitive $n$-gram data triggers eliminate most mid-run spikes.
- **BF16 update swamping:** BF16 has only a 7-bit mantissa. Updating BF16 parameters directly without **FP32 master weights** (or Kahan summation / stochastic rounding) causes small LR updates to underflow to zero. Always verify optimizer master-weight dtype.
- **FP8 training:** Prefer fine-grained blockwise scaling (`1x128` activations, `128x128` weights, DeepSeek-V3) over brittle tensor-wise scaling, and treat FP8 recipes as architecture- and hardware-specific hypotheses.

## Distributed Failure Modes and Debugging

- **Collective hangs:** Watch for uneven final microbatches across ranks, conditional vision/MoE branches executed on only a subset of ranks, and `DistributedSampler` padding silently duplicating evaluation items (use an unpadded eval sampler or deduplicate by item ID).
- **Duplicate per-rank seeds:** Seed every rank as `base_seed + global_rank` (and worker `seed + worker_id`) so DP ranks do not sample identical batches or identical RL rollouts.
- **Fail-fast diagnostics:** Set `TORCH_NCCL_ASYNC_ERROR_HANDLING=1` (modern replacement for legacy `NCCL_ASYNC_ERROR_HANDLING`), bounded heartbeat timeouts, `TORCH_DISTRIBUTED_DEBUG=DETAIL`, and flight recorder (`TORCH_NCCL_TRACE_BUFFER_SIZE`) to capture desynchronized collectives.

## Exact Checkpoint Resume

Saving only `model.state_dict()` is **not** a valid resume—restarting AdamW with zeroed first/second moments at non-zero LR produces a resume loss spike.

- Persist: (1) sharded model + optimizer states via PyTorch DCP (`torch.distributed.checkpoint`), (2) LR scheduler + GradScaler step, (3) per-rank Python/NumPy/CPU/CUDA RNG states, and (4) deterministic dataloader cursor (`StatefulDataLoader` or shard/offset state).
- **Resume verification test:** Run 5 steps, checkpoint at step 3, reload into a fresh process, and run steps 4–5. Require **exact sample-ID order**, exact LR/scheduler state, and populated optimizer states; compare numerical loss against a repeat-run noise floor (require bitwise identity only under deterministic configurations).
- **Full-disk guard:** Verify free disk space exceeds `2 × checkpoint_size` before writing; write to a temporary directory and atomically rename to avoid corrupting the last good checkpoint on disk exhaustion.

## Shared Multi-GPU Node Hygiene

- **GPU pinning & UUIDs:** Pin `CUDA_VISIBLE_DEVICES` explicitly before importing `torch`/vLLM. On shared hosts, verify logical indices map to the exact allocated physical **GPU UUIDs** (`nvidia-smi -L` and `--query-compute-apps`)—watch for Ray/vLLM physical-vs-logical index bugs and NUMA affinity.
- **Port & socket isolation:** Set a unique `MASTER_PORT` (and `NCCL_SOCKET_IFNAME` where required) and isolated `/tmp` socket paths so concurrent jobs on the same host do not collide.
- **`/dev/shm` and systemd `RemoveIPC=yes`:** Check `df -h /dev/shm` (require `>= 4 GiB`; Docker's default 64 MB crashes DataLoader workers and NCCL—pass `--shm-size` or `--ipc=host`). On Linux hosts with `/etc/systemd/logind.conf` setting `RemoveIPC=yes` and no user lingering (`loginctl show-user`), logging out of SSH deletes POSIX `/dev/shm` segments and kills background NCCL jobs.
- **Storage hierarchy:** Keep `HF_HOME`, `TORCH_HOME`, `TRITON_CACHE_DIR`, `TMPDIR`, and checkpoints off small OS boot partitions; use fast local NVMe for scratch caches and persistent storage for checkpoints (local NVMe wipes on instance stop or preemption). On unified-memory boxes, monitor host page-cache pressure alongside GPU allocations.
