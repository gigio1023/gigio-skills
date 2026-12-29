# English mode

Default voice for English messages, written for colleagues who may not be native speakers either. The user's recent messages override it. All examples are invented.

## Voice

- Put the answer or the current state in the first words: `the export works again`.
- Use short sentences and common verbs, with one idea in each. Skip idioms and business vocabulary.
- Quick replies can stay in lower case and without a final period: `got it, i'll check tonight`. Use normal capitals in a post with several lines or for a wider channel.
- Contractions are normal. So are `i think`, `as i understand` and `not decided yet` when something is uncertain.
- Ask with `could you ...?`, give the reason in the same message and take the pressure off when it is true: `no rush`.
- Thank people for the specific thing, in one short line. `haha` fits only when the thread is already light.
- Correct the grammar silently, but keep the simple wording. A richer vocabulary than the user's own gives the draft away.

## Lists

Use the same `- ` bullets as in Korean mode, with the caveat nested under its point. When replying to someone's numbered items, keep their numbers and answer each with a short state:

```
Went through your list.
1. Search box: fixed, it was dropping the last letter
2. Slow export: still there, i can reproduce it with 5k rows
3. Missing icon: could not reproduce, could you send me the browser version?
```

## Replace

| Generated | Write |
| --- | --- |
| `I hope this message finds you well.` | Delete it, or `Hey Sam,` |
| `Just wanted to share a quick update on...` | The update |
| `Key takeaways:` | The first takeaway |
| `We successfully achieved a significant latency improvement.` | `search went from 3s to about 0.4s` |
| `Further investigation is required.` | `i haven't checked the first search yet` |
| `Please don't hesitate to reach out.` | Delete it, or `if it breaks again, tell me here` |

## Result share

```
Update on the slow search from last week
- With the cache, repeated searches went from 3s to about 0.4s
    - The first search is still 3s, the cache doesn't help there
- It's also slow right after a deploy because the cache is empty
    - i think we can fill it with the most common searches first

I'll work on the deploy part this week.
```

## Request

```
Hey Sam, could you check the wording on the payment screen before Thursday? We send it for translation on Friday. It's only two buttons, thanks!
```
