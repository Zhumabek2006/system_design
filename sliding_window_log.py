import time
from collections import deque


class SlidingWindowLog:
	"""Sliding window using an event timestamp log (deque).

	Stores timestamps of recent events and expires them on each check.
	"""

	def __init__(self, limit: int, window_size: float):
		self.limit = int(limit)
		self.window_size = float(window_size)
		self.events = deque()

	def _now(self) -> float:
		return time.time()

	def allow_request(self, timestamp: float | None = None) -> bool:
		if timestamp is None:
			timestamp = self._now()

		cutoff = timestamp - self.window_size
		while self.events and self.events[0] <= cutoff:
			self.events.popleft()

		if len(self.events) < self.limit:
			self.events.append(timestamp)
			return True
		return False


if __name__ == "__main__":
	rl = SlidingWindowLog(limit=3, window_size=1.0)
	print([rl.allow_request() for _ in range(4)])

