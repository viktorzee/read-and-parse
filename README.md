# LogSentry — Week 1: Parsing Authentication Logs

## ⚖️ Legal and ethical note

**Scanning, attacking, or analysing systems you do not own, or do not have written permission to test, is illegal** (for example under Nigeria's Cybercrimes (Prohibition, Prevention, etc.) Act 2015, the UK Computer Misuse Act, and the US Computer Fraud and Abuse Act), and it is unethical. Only analyse logs from systems you own or have explicit written authorisation to work on.

**This project uses only generated sample logs.** Every username and IP address in `sample_auth.log` is made up, and all IPs are in the private `192.168.1.x` range. No real system, user, or network was touched.

## What this is

Authentication logs record every login attempt: who, from where, when, and whether it worked. Defenders read them to spot brute-force attempts, password spraying, compromised accounts, and logins from unexpected places. Turning raw log text into structured data is the first step in any of that analysis.

`logsentry.py` reads a login log line by line and uses a regular expression with named groups to pull out:

| Field       | Example           |
|-------------|-------------------|
| `timestamp` | `2026-12-01 08:05:51` |
| `user`      | `charlie`         |
| `ip`        | `192.168.1.27`    |
| `status`    | `SUCCESS` / `FAILED` |

Each valid line becomes a dictionary in a list. Lines that don't match the format (for example the empty username, the `MAYBE` status and the blank line) are counted and skipped, so they never crash the script.

## Files

- `sample_auth.log`: 65 lines of generated login events (60 valid, 5 deliberately malformed)
- `logsentry.py`: the parser
- `README.md`: this file

## Log format

```
YYYY-MM-DD HH:MM:SS LOGIN user=<name> ip=<IPv4> status=<SUCCESS|FAILED>
```

## Usage

Requires Python 3 (standard library only).

```bash
python3 logsentry.py
```

It prints every line of `sample_auth.log` as it reads it, then the summary.

## Sample output

```
...each log line is printed first...

Total lines:       65
Successful logins: 37
Failed logins:     23
Malformed lines:   5
```

## Verifying the counts by hand

The summary was checked against an independent count with `grep`:

```bash
wc -l < sample_auth.log                                                                     # 65
grep -cE '^[0-9-]{10} [0-9:]{8} LOGIN user=\w+ ip=[0-9.]+ status=SUCCESS$' sample_auth.log  # 37
grep -cE '^[0-9-]{10} [0-9:]{8} LOGIN user=\w+ ip=[0-9.]+ status=FAILED$'  sample_auth.log  # 23
```

## Done-when checklist

- [x] Every valid line is parsed into timestamp, user, IP and status
- [x] Summary counts match a manual count
- [x] Malformed lines are counted and skipped without crashing
- [x] README contains the legal and ethical note
- [ ] Stretch: log file path accepted as a command-line argument (argparse), not done yet

## Something to notice

The end of the log has five `FAILED` logins for `admin` from `192.168.1.99`, three seconds apart. That's what a brute-force attempt looks like, and detecting patterns like it is a natural next step.
