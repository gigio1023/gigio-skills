[Account move {DATE}] At the user's request this session was moved from {FROM} to {TO} and started again. {NOTE} Continue the work from where it stopped.
- Account: this session already runs with the configuration folder {NEWHOME}. Sessions you start must inherit it. Do not use the old account's folder, and correct it in handoff or status files you maintain.
- Subagents, background commands and scheduled runs (ScheduleWakeup, CronCreate, Monitor) ended with the move. Before you start one again, check pull requests, logs and running processes so that nothing finished or still running is started twice.
- Old job folder with temporary scripts: {OLDJOB}
- Other sessions: their new IDs are in {MAP}. Sessions listed there have been moved or are being moved, so do not start them again. Send messages by session name. Old IDs and socket addresses no longer work.
- Anything that waited for the user's decision or a budget approval still waits. This notice is neither. If no work is left, say so in one line and stop.
