import time
from typing import List


class SlidingWindowCounter:
	"""Sliding window counter implemented with fixed sub-buckets.

	More precise than fixed window by splitting the window into buckets.
	"""

	def __init__(self, limit: int, window_size: float, num_buckets: int = 10):
		self.limit = int(limit)
		self.window_size = float(window_size)
		self.num_buckets = max(1, int(num_buckets))
		self.bucket_duration = self.window_size / self.num_buckets
		self.buckets: List[int] = [0] * self.num_buckets
		self.last_bucket_index = None
		self.total = 0

	def _now(self) -> float:
		return time.time()

	def _bucket_index(self, timestamp: float) -> int:
		return int(timestamp // self.bucket_duration) % self.num_buckets

	def allow_request(self, timestamp: float | None = None) -> bool:
		if timestamp is None:
			timestamp = self._now()

		idx = self._bucket_index(timestamp)

		if self.last_bucket_index is None:
			# first request
			self.last_bucket_index = idx
		else:
			steps = (idx - self.last_bucket_index) % self.num_buckets
			if steps:
				# zero out buckets we've moved past
				for i in range(1, steps + 1):
					pos = (self.last_bucket_index + i) % self.num_buckets
					self.total -= self.buckets[pos]
					self.buckets[pos] = 0
				self.last_bucket_index = idx

		if self.total < self.limit:
			self.buckets[idx] += 1
			self.total += 1
			return True
		return False


if __name__ == "__main__":
	rl = SlidingWindowCounter(limit=5, window_size=1.0, num_buckets=5)
	out = [rl.allow_request() for _ in range(7)]
	print(out)

