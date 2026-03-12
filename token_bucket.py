import time


class TokenBucket:
	"""Token bucket rate limiter.

	- `rate` is tokens per second refill rate.
	- `capacity` is maximum tokens.
	Each allow_request consumes 1 token.
	"""

	def __init__(self, rate: float, capacity: float):
		self.rate = float(rate)
		self.capacity = float(capacity)
		self.tokens = float(capacity)
		self.last = time.time()

	def _now(self) -> float:
		return time.time()

	def _refill(self, timestamp: float) -> None:
		if timestamp <= self.last:
			return
		delta = timestamp - self.last
		self.tokens = min(self.capacity, self.tokens + delta * self.rate)
		self.last = timestamp

	def allow_request(self, timestamp: float | None = None) -> bool:
		if timestamp is None:
			timestamp = self._now()

		self._refill(timestamp)
		if self.tokens >= 1.0:
			self.tokens -= 1.0
			return True
		return False


if __name__ == "__main__":
	rl = TokenBucket(rate=2.0, capacity=2.0)
	print([rl.allow_request() for _ in range(4)])

