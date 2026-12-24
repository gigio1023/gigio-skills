# Korean Review Voice

Use this when the review is written in Korean. It adapts the [review voice](../SKILL.md#review-voice) to how maintainers of public Korean projects write to contributors. The rules on evidence, targets, and authorization stay the same.

## Endings

Write in polite Korean. `-습니다` works in every repository, and `-어요` fits one whose reviewers already use it. Follow the existing threads. Report style, such as `-한다`, `-할 것`, or noun-ending fragments, reads as a document pasted into a conversation.

Choose the ending by what you know and what you want the author to do:

| Situation | Ending | Example |
| --- | --- | --- |
| Reproduced, or read directly in the code | Plain statement | `Node 20에서 실행하면 실패합니다.` |
| Likely, not run | `~것 같습니다`, `~보입니다` | `재시도 중에 순서가 바뀔 수 있을 것 같습니다.` |
| Must fix | The fact, then `~해 주세요` | `여기서 lock이 풀리지 않습니다. finally로 옮겨 주세요.` |
| Suggestion the author may decline | `~하면 어떨까요?`, `~하면 좋을 것 같습니다` | `이름을 retryLimit으로 맞추면 어떨까요?` |
| Real question | `~인가요?`, `이유가 궁금합니다` | `삭제된 항목도 여기 나와야 하나요?` |

`~것 같습니다` on a reproduced defect hides that you checked it, and `어떨까요?` on a must-fix reads as optional. Use one softener per sentence at most.

## Length

- One or two sentences cover most inline comments. Use a third for the path that breaks when the author cannot see it from the diff.
- Start with the code or the behavior. Skip greetings, praise, and an introduction such as `다음 사항을 확인했습니다`.
- Attach a `suggestion` block when the fix is a few lines, with a single sentence for the reason or none when it is obvious.
- Thank the author once, in the review body.

## Optional comments

Follow the repository's marker. Korean projects write `마이너)`, `nit:`, or a `Pn` label, and `Q)` for a question. In the [published Pn convention](https://corp.banksalad.com/blog/tech/banksalad-code-review-culture/), P1 and P2 go with `REQUEST_CHANGES`, P3 with `COMMENT`, and P4 and P5 with `APPROVE`. Use `Pn` only where the repository already does; elsewhere `마이너)` or `nit:` is understood without a key.

## Approval

Write one line, two when the author has something to do. Put the verdict first, then what the author has to know next, then thanks.

```markdown
LGTM. 기여 감사합니다!
```

```markdown
LGTM입니다. main이랑 충돌 나던 부분은 제가 풀어서 올려두었습니다. 고생하셨습니다!
```

```markdown
좋습니다. README 예시는 다음 PR에서 같이 고쳐 주시면 될 것 같습니다. 감사합니다!
```

- Say so when you pushed a commit to the author's branch, and name what changed if the author's own content is different now.
- Name a part you did not review when the author might assume you did: `배포 스크립트 쪽은 제가 잘 몰라서 못 봤습니다.`
- Leave out headings, bold text, test counts, the list of checks, and a summary of the PR.

## Requesting changes

Say how many things to fix and leave the detail inline.

```markdown
방향은 좋습니다. 머지 전에 두 군데만 고쳐 주세요. 코멘트로 남겨두었습니다.
```

## Wording to replace

| Reads as generated or translated | Write |
| --- | --- |
| `본 PR은 전반적으로 잘 구성되어 있습니다.` | Delete it, or `좋습니다.` in the approval |
| `~에 대한 수정이 필요합니다` | `~를 고쳐 주세요` |
| `~하는 것을 권장드립니다` | `~하면 좋을 것 같습니다` |
| `잠재적인 문제가 발생할 수 있습니다` | The input and what happens |
| `훌륭한 작업입니다!` | `고생하셨습니다!` or `감사합니다!` |
| `검토 결과 이상이 없음을 확인했습니다.` | `LGTM입니다.` |

## Inline examples

Must fix:

```markdown
main에 이미 `0012_add_index.sql`이 있어서 이대로 합치면 `0012`가 둘이 됩니다. 파일 이름이 달라 git은 충돌로 알리지 않고, CI도 이 branch만 돌려서 머지한 뒤에야 드러납니다. 다음 빈 번호로 옮겨 주세요.
```

Suggestion:

```markdown
`send()`가 재시도 횟수까지 정하고 있어서 호출하는 쪽에서 바꿀 방법이 없습니다. 인자로 받으면 어떨까요?
```

Optional:

```markdown
마이너) 이 변수는 한 번만 쓰여서 바로 넘겨도 될 것 같습니다.
```

Question:

```markdown
만료된 token도 여기서 통과시키는 이유가 궁금합니다. 갱신 요청 때문인가요?
```

## Basis

The defaults above come from public GitHub reviews read on 2026-12-24, with all examples written for this guide.

- **Inline comments:** 1,606 thread-opening comments with Korean prose, from the 500 most recent comments in each of 23 projects. In the code projects, 84% of 426 comments have at most two sentences, 40% contain `같습니다` or `같아요`, 18% ask a question, and 3% use a bare `~하세요`. The code projects include [bezier-react](https://github.com/channel-io/bezier-react), [fixture-monkey](https://github.com/naver/fixture-monkey), [stackflow](https://github.com/daangn/stackflow), and [seed-design](https://github.com/daangn/seed-design).
- **Approvals:** 2,063 approvals by someone other than the author, from the 250 most recent pull requests in each of 20 projects. 763 have no body. Of the 180 written in Korean, 151 are 40 characters or shorter and 121 thank the author. Most of these 180 come from documentation translation projects such as [ko.react.dev](https://github.com/reactjs/ko.react.dev) and [tutorials-kr](https://github.com/PyTorchKR/tutorials-kr), so follow the repository's own approvals when it has them.
