import time


class LeakyBucket:
	"""Leaky bucket (aka token drain) rate limiter.

	- `leak_rate` is units per second removed from the bucket.
	- `capacity` is maximum queued units.
	Each request occupies 1 unit; if bucket full the request is rejected.
	"""

	def __init__(self, leak_rate: float, capacity: float):
		self.leak_rate = float(leak_rate)
		self.capacity = float(capacity)
		self.level = 0.0
		self.last = time.time()

	def _now(self) -> float:
		return time.time()

	def _leak(self, timestamp: float) -> None:
		if timestamp <= self.last:
			return
		delta = timestamp - self.last
		leaked = delta * self.leak_rate
		self.level = max(0.0, self.level - leaked)
		self.last = timestamp

	def allow_request(self, timestamp: float | None = None) -> bool:
		if timestamp is None:
			timestamp = self._now()

		self._leak(timestamp)
		if self.level + 1.0 <= self.capacity:
			self.level += 1.0
			return True
		return False


if __name__ == "__main__":
	rl = LeakyBucket(leak_rate=1.0, capacity=2.0)
	print([rl.allow_request() for _ in range(4)])

