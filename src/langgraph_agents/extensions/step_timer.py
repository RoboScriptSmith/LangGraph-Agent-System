import time
class StepTimer:
    def __enter__(self): self.s=time.perf_counter(); return self
    def __exit__(self, *a): self.ms=round((time.perf_counter()-self.s)*1000,3)
