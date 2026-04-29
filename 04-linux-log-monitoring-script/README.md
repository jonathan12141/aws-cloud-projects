# Linux Log Monitoring Script

## Overview

This project is a Bash script that scans Linux log files for failed login attempts, errors, warnings, and suspicious IP activity.

The goal is to demonstrate cloud operations fundamentals, Linux command-line skills, and basic security monitoring.

## Business Problem

Cloud systems generate large log files, and important warnings or security signals can be difficult to identify manually. A lightweight script can summarize key events and help an administrator quickly spot issues.

## Tools Used

- Bash
- grep
- awk
- sort
- uniq
- Linux log files

## What the Script Reports

- Failed SSH login attempts
- Top suspicious IP addresses
- Error and warning lines
- Summary counts

## Example Usage

```bash
chmod +x scripts/log_monitor.sh
./scripts/log_monitor.sh /var/log/auth.log
```

## Reliability and Security Considerations

- The script does not modify log files.
- It prints a summary rather than exposing full sensitive logs.
- It can be scheduled with cron for recurring checks.
- In production, this could be replaced or supplemented by CloudWatch Logs, GuardDuty, or a SIEM tool.

## Future Improvements

- Export results to a timestamped report
- Send alerts through email or SNS
- Integrate with CloudWatch Logs
- Add configurable thresholds
