---
name: colab-gpu
description: Runs work on Google Colab GPUs from the terminal with the colab command, without losing results or paid units. Checks which GPUs (T4, L4, G4, A100) are free now, starts one, runs a job, brings results home, stops the machine, and lists the mistakes that lost runs before. Use it whenever the user mentions Colab, a rented or cloud GPU, compute units, "which GPUs are free", "run this on the GPU", a session that died, or a notebook machine that must stay on.
---

# Colab GPU

## Which GPU is free
Run `scripts/gpus.sh`. There is no list of free cards: the only way to know is to ask for one. The script asks for each, stops it at once and shows what is still on. A free card is on for a few seconds, which costs a little. "No answer" usually means full, and it can change within minutes.

| Card | Memory | Units per hour (approx.) | Usually |
|---|---|---|---|
| T4 | 15 GB | 1.5 to 2 | free |
| L4 | 22.5 GB | 2.7 | free, but not always |
| G4 | 96 GB | 7 to 10 | often full |
| A100 | 40 or 80 GB, ask with `--high-mem` | 10 to 15 | often full |

Measured on one paid account in December 2026. Plans differ, so check `colab usage`.

## A run, step by step
1. Say the card, the hours and the cost, and get a yes. A yes counts for that day and that job.
2. `colab usage` and `colab sessions`: enough units, nothing forgotten.
3. Test the job small on a T4 or the laptop first.
4. `colab new -s work --gpu L4`, then `colab install -s work ...` and `colab upload`.
5. Time the first piece, then work out the total. Stop if it doesn't fit.
6. Put the piece that decides something first. Download each result as soon as it is done, and compare its sha256.
7. `colab stop -s work`, then `colab sessions` must say that nothing is active. Tell the user it is off.

For one script, `colab run --gpu L4 job.py` starts, runs and stops by itself.

## Mistakes that cost us runs or money
| Mistake | Do this |
|---|---|
| The laptop slept or its battery ran down, and the machine ended about 20 minutes later | Mains on, lid open, block sleep. On GNOME both `systemd-inhibit` and `gnome-session-inhibit`. Or start the job from a server that is always on |
| Results stayed on the machine and died with it | Bring each one home when it is finished, or write to Drive |
| The machine stayed on with nothing to do | An idle machine costs the same. Stop it in the same step that finishes the job |
| A request timed out and was taken for "no" | It can still succeed. Run `colab sessions` after every timeout |
| "Is it free?" was answered from an old note | Run the check. Say the time of the check |
| Waiting on a full G4 | No answer in 15 to 30 seconds: take the next card, tell the user |
| Heavy work went to the laptop because the card was full | Never without asking. Take a smaller card or wait |
| Several jobs filled the memory, seen only as `OPTIX_ERROR_UNKNOWN` or `CUDA_ERROR_LAUNCH_FAILED` | Add up the memory of all jobs before starting another; read `nvidia-smi` |
| `colab exec` hung while another job ran | It waits for the kernel. Let one runner on the machine read a queue file, and upload new orders to it |
| Two `colab` commands at once on one session | One at a time, with a lock held by the shell |
| `colab exec` failed after 30 quiet seconds | `--timeout 0`, or print something every minute |
| `colab download` turned a `.py` file into notebook JSON | Compare code by sha256 on the machine; pack files as `.tar.gz` |
| Two processes shared one work folder | One folder for each process |
| Somebody else's session was stopped | Stop by name. Never `colab stop --all` unless the user says so |

## Limits
Colab can end any session early, paid or not. Save partial results so that a job can go on from the last piece. Sign-in is a Google key with Cloud and Drive rights: never print it, copy it into a repo or send it.
