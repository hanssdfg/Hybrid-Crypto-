import time

def measure_throughput(data_size_bytes: int, time_seconds: float) -> float:
    """Calculates throughput in Megabytes per second (MB/s)."""
    if time_seconds == 0:
        return 0.0
    mb = data_size_bytes / (1024 * 1024)
    return mb / time_seconds
