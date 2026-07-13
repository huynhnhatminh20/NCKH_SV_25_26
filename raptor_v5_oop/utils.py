import gc
import threading
import time
import torch


class ProgressKeepAlive:
    def __init__(self, interval: int = 240):
        self.interval = interval
        self.running = False
        self._thread = None

    def start(self) -> None:
        self.running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self.running = False

    def _run(self) -> None:
        while self.running:
            time.sleep(self.interval)
            if torch.cuda.is_available():
                used = torch.cuda.memory_allocated() / 1e9
                print(f"[KeepAlive] {time.strftime('%H:%M:%S')} GPU: {used:.2f}GB used", flush=True)


def free_gpu_memory(label: str = "") -> None:
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        alloc = torch.cuda.memory_allocated() / 1e9
        total = torch.cuda.get_device_properties(0).total_memory / 1e9
        print(f"GPU [{label}]: {alloc:.2f}GB used / {total:.1f}GB total")

