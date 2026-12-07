import os
import time
import threading
import psutil


class PerformanceMonitor:

    def __init__(self, interval=0.05):
        self.main_process = psutil.Process(os.getpid())
        self.interval = interval

        self.start_time = None
        self.end_time = None

        self.total_cpu_time = 0
        self.peak_memory = 0
        self.current_memory = 0

        self.process_cpu_times = {}
        self.running = False
        self.monitor_thread = None

    def get_all_processes(self):
        processes = [self.main_process]

        try:
            processes.extend(
                self.main_process.children(recursive=True)
            )
        except psutil.Error:
            pass

        return processes

    def sample_processes(self):
        total_memory = 0

        for process in self.get_all_processes():
            try:
                pid = process.pid

                cpu_times = process.cpu_times()
                current_cpu_time = (
                    cpu_times.user + cpu_times.system
                )

                previous_cpu_time = self.process_cpu_times.get(
                    pid,
                    current_cpu_time
                )

                cpu_difference = (
                    current_cpu_time - previous_cpu_time
                )

                if cpu_difference > 0:
                    self.total_cpu_time += cpu_difference

                self.process_cpu_times[pid] = current_cpu_time

                total_memory += process.memory_info().rss

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        memory_mb = total_memory / (1024 * 1024)

        self.current_memory = memory_mb

        self.peak_memory = max(
            self.peak_memory,
            memory_mb
        )

    def monitor_loop(self):
        while self.running:
            self.sample_processes()
            time.sleep(self.interval)

        self.sample_processes()

    def start(self):
        self.total_cpu_time = 0
        self.peak_memory = 0
        self.current_memory = 0
        self.process_cpu_times = {}

        self.start_time = time.perf_counter()

        self.sample_processes()

        self.running = True

        self.monitor_thread = threading.Thread(
            target=self.monitor_loop,
            daemon=True
        )

        self.monitor_thread.start()

    def stop(self, total_data):
        self.running = False

        if self.monitor_thread is not None:
            self.monitor_thread.join()

        self.end_time = time.perf_counter()

        execution_time = (
            self.end_time - self.start_time
        )

        cpu_usage = (
            self.total_cpu_time / execution_time * 100
            if execution_time > 0 else 0
        )

        throughput = (
            total_data / execution_time
            if execution_time > 0 else 0
        )

        return {
            "execution_time": execution_time,
            "cpu_usage": cpu_usage,
            "memory_usage": self.current_memory,
            "peak_memory": self.peak_memory,
            "throughput": throughput,
        }


if __name__ == "__main__":
    monitor = PerformanceMonitor()

    monitor.start()

    total = 0

    for number in range(5_000_000):
        total += number

    result = monitor.stop(total_data=5_000_000)

    print("\n========== HASIL MONITORING ==========")
    print(
        f"Waktu eksekusi : "
        f"{result['execution_time']:.4f} detik"
    )
    print(
        f"Penggunaan CPU : "
        f"{result['cpu_usage']:.2f}%"
    )
    print(
        f"Penggunaan RAM : "
        f"{result['memory_usage']:.2f} MB"
    )
    print(
        f"Peak RAM       : "
        f"{result['peak_memory']:.2f} MB"
    )
    print(
        f"Throughput     : "
        f"{result['throughput']:.2f} data/detik"
    )
