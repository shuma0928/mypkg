import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class SysMonitor(Node):
    def __init__(self):
        super().__init__("sys_monitor")
        self.pub_cpu = self.create_publisher(Float32, "sys_monitor/cpu_usage", 10)
        self.pub_mem = self.create_publisher(Float32, "sys_monitor/memory_usage", 10)
        self.pub_temp = self.create_publisher(Float32, "sys_monitor/cpu_temp", 10)
        self.prev_idle = 0
        self.prev_total = 0
        self.create_timer(1.0, self.cb)

    def read_cpu_usage(self):
        try:
            with open("/proc/stat", "r") as f:
                fields = f.readline().split()[1:]
            values = [int(v) for v in fields]
            idle = values[3] + values[4]
            total = sum(values)
            diff_idle = idle - self.prev_idle
            diff_total = total - self.prev_total
            self.prev_idle = idle
            self.prev_total = total
            if diff_total == 0:
                return 0.0
            return 100.0 * (1.0 - diff_idle / diff_total)
        except OSError:
            return -1.0

    def read_memory_usage(self):
        try:
            info = {}
            with open("/proc/meminfo", "r") as f:
                for line in f:
                    parts = line.split(":")
                    if len(parts) == 2:
                        info[parts[0].strip()] = int(parts[1].strip().split()[0])
            total = info.get("MemTotal", 0)
            available = info.get("MemAvailable", info.get("MemFree", 0))
            if total == 0:
                return 0.0
            return 100.0 * (total - available) / total
        except OSError:
            return -1.0

    def read_cpu_temp(self):
        try:
            with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                return float(f.read().strip()) / 1000.0
        except (OSError, ValueError):
            return -1.0

    def cb(self):
        msg_cpu = Float32()
        msg_cpu.data = float(self.read_cpu_usage())
        self.pub_cpu.publish(msg_cpu)

        msg_mem = Float32()
        msg_mem.data = float(self.read_memory_usage())
        self.pub_mem.publish(msg_mem)

        msg_temp = Float32()
        msg_temp.data = float(self.read_cpu_temp())
        self.pub_temp.publish(msg_temp)


def main():
    rclpy.init()
    node = SysMonitor()
    rclpy.spin(node)
