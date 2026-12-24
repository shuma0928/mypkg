#!/bin/bash

dir=~
[ "$1" != "" ] && dir="$1"
cd "$dir/ros2_ws"
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash

timeout 15 ros2 launch mypkg sys_monitor.launch.py > /tmp/sys_monitor.log 2>&1 &
PID=$!
sleep 3

timeout 10 ros2 topic echo --once /sys_monitor/cpu_usage > /tmp/cpu.log
timeout 10 ros2 topic echo --once /sys_monitor/memory_usage > /tmp/mem.log
timeout 10 ros2 topic echo --once /sys_monitor/cpu_temp > /tmp/temp.log

kill $PID 2>/dev/null || true
wait $PID 2>/dev/null || true

echo "=== cpu_usage ==="
cat /tmp/cpu.log
echo "=== memory_usage ==="
cat /tmp/mem.log
echo "=== cpu_temp ==="
cat /tmp/temp.log

grep -q 'data:' /tmp/cpu.log && \
grep -q 'data:' /tmp/mem.log && \
grep -q 'data:' /tmp/temp.log
