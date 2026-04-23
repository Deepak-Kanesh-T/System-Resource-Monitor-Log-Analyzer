#!/bin/bash

echo "Starting System Monitor..."
python3 monitor.py &
MONITOR_PID=$!

sleep 20

echo "Stopping Monitor..."
kill $MONITOR_PID

echo "Running Log Analyzer..."
python3 analyzer.py