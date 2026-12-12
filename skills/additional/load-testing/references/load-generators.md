# Generator checks

Prefer the project's benchmark client. Keep exact tool versions, flags, workload files and deployment-specific commands in its run record. Check the installed version's help before using a flag. Installing dependencies needs separate authority.

| Workload | Generator behavior to verify | Failure signal |
| --- | --- | --- |
| Independent arrivals | Scheduled starts continue when responses slow | Dropped iterations or actual starts lagging the schedule |
| Fixed pool | Active clients and think time match the workload | Lower send rate concealed by a constant worker count |
| Streaming | First token, token counts and completion use distinct timestamps | Chunk buffering hides early tokens or inflates token counts |
| Retries | Requests and attempts have separate counts | Additional attempts inflate offered traffic |

A client that waits for a slow response before sending the next planned arrival omits the waiting time that an independent caller would have experienced. Compare scheduled starts, actual starts and completions over the same observation window. Retain dropped starts separately. When only successful response times are available, report the missing population and avoid conclusions about all requests.
