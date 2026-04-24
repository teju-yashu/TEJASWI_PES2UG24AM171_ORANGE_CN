#!/bin/bash

echo "Starting Ryu Controller..."
ryu-manager controller.py &
CONTROLLER_PID=$!

sleep 3

echo "Starting Mininet Topology..."
python topology.py

echo "Stopping Controller..."
kill $CONTROLLER_PID