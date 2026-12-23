# Speed, machines, long runs and not losing work

## Before anything runs longer than ten minutes
1. Can a sum, one spot or stored data answer it? Do that first.
2. Write the pass line and the end line.
3. Time one small piece. Multiply. Say the time and cost before starting the rest.
4. Test the whole chain once on the smallest case: start, result saved, result brought home, result read.
5. Change one thing at a time, in its own small file, and print what the change did ("furniture 49 to 15"). A change that never reached the test looks like "no effect".

## Get the most from a machine
- Find out what is slow before optimising: processor, graphics card, memory, disk or waiting. On our rented machine the processor was the slow part, so a faster card alone would not have helped.
- Run several processes on one card until memory or processor is full. In our case 5 to 7 fitted. Each gets its own folder: two that shared one read each other's files.
- Use a job queue as a text file that is read again before each job, so new lines and a new order count while it runs. Every job has a time limit, because one can hang for good.
- Put the job that decides most first. A machine can vanish at any time.
- Split a long job into pieces that are saved one by one, and skip finished pieces at restart.
- Compute only the places that matter, and reuse stored results. Name stored tables after all their settings, so an old one is never taken for a new one.
- Results that will be subtracted or compared come from the same run, with the same settings.
- After any change to paths or storage, time the first piece again.

## The owner's own computer
Light work only: editing, reading, short sums. Heavy runs go where the owner said. If the rented machine is full, wait or take the next one they allowed; never fall back to their laptop without asking. Cap the cores, watch memory and disk, and stop only what you started, by its number.

## Rented machines
- Money needs a yes: which machine, price per hour, how long, what it answers. A new day needs a new yes.
- Keep the list "Running right now" in `RESTART.md` true.
- Fetch each result as soon as it exists, and compare sizes or checksums after copying.
- Stop the machine when the queue is empty, then list the sessions to see that none is left. Tell the owner.
- A session that hangs on the laptop dies when the laptop sleeps. Check mains power and battery first.

## Night and long work
Only when the owner asks for it.
- Set an alarm that wakes you every 20 to 30 minutes (the cron or loop tool) and a watcher that wakes you when a job ends. If a turn ends with nothing running, everything stops.
- On Linux keep the computer awake with both locks. The first alone did not stop the desktop's own battery timer, and we lost three scans: `systemd-inhibit --what=idle:sleep sleep <seconds>` and `gnome-session-inhibit --inhibit suspend:idle sleep <seconds>`.
- Each time you wake: read what finished, write it down, start the next thing, check power, disk and the clock.
- At the end remove the alarms, locks and watchers.

## Never lose work
- Scratch folders are emptied at a restart. Anything needed tomorrow lives in the project.
- Commit after each result, with a message that says what was found. Look for passwords, keys, names and addresses before each push. Check whether the repository is public.
- Big raw files don't go into git. Give them a second copy and write down where. A second copy exists when it was compared, and counts only then.
- Keep failed tries and old figures under a dated name. They stop the next one from repeating them.
- Delete big or old data only on the owner's word.
- Take times from the clock (`date`), never from your head. A pass mark with a wrong time looks as if it was written afterwards.
- Keep a list of what must be installed, with the one line that rebuilds it.
