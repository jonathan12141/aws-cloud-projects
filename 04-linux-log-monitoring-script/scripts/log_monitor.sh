#!/bin/bash

LOG_FILE="$1"

if [ -z "$LOG_FILE" ]; then
  echo "Usage: ./log_monitor.sh /path/to/logfile"
  exit 1
fi

if [ ! -f "$LOG_FILE" ]; then
  echo "Error: file not found: $LOG_FILE"
  exit 1
fi

echo "Log Monitoring Report"
echo "====================="
echo "File scanned: $LOG_FILE"
echo ""

echo "Failed login attempts:"
grep -i "failed password" "$LOG_FILE" | wc -l
echo ""

echo "Top suspicious IP addresses:"
grep -i "failed password" "$LOG_FILE" | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr | head -10
echo ""

echo "Error lines:"
grep -i "error" "$LOG_FILE" | wc -l
echo ""

echo "Warning lines:"
grep -i "warning" "$LOG_FILE" | wc -l
echo ""

echo "Recent errors and warnings:"
grep -Ei "error|warning" "$LOG_FILE" | tail -10
