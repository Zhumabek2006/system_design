import time


class FixedWindowCounter:
	"""Fixed window counter rate limiter.

	`allow_request()` returns True if request allowed, False otherwise.
	"""

	def __init__(self, limit: int, window_size: float):
		self.limit = int(limit)
		self.window_size = float(window_size)
		self.window_start = 0.0
		self.count = 0

	def _now(self) -> float:
		return time.time()

	def allow_request(self, timestamp: float | None = None) -> bool:
		if timestamp is None:
			timestamp = self._now()

		window_start = int(timestamp // self.window_size) * self.window_size
		if window_start != self.window_start:
			self.window_start = window_start
			self.count = 0

		if self.count < self.limit:
			self.count += 1
			return True
		return False


if __name__ == "__main__":
	rl = FixedWindowCounter(limit=3, window_size=1.0)
	print([rl.allow_request() for _ in range(5)])

