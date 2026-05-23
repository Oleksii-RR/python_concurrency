import math
import time
import logging
import threading
import multiprocessing
from concurrent.futures import ThreadPoolExecutor


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)


class PrimeFinder:
    def __init__(self, limit=1_000_000):
        self.numbers = list(range(2, limit + 1))
        self.primes = []
        self.lock = threading.Lock()

    @staticmethod
    def is_prime(number):
        if number < 2:
            return False

        for i in range(2, int(math.sqrt(number)) + 1):
            if number % i == 0:
                return False

        return True

    def find_prime(self, number):
        if self.is_prime(number):
            with self.lock:
                self.primes.append(number)

    def run_sequential(self):
        start = time.perf_counter()

        self.primes = []

        for number in self.numbers:
            self.find_prime(number)

        return time.perf_counter() - start

    def run_threading(self):
        start = time.perf_counter()

        self.primes = []

        with ThreadPoolExecutor(max_workers=4) as executor:
            executor.map(self.find_prime, self.numbers)

        return time.perf_counter() - start

    def run_multiprocessing(self):
        start = time.perf_counter()

        with multiprocessing.Pool(processes=multiprocessing.cpu_count()) as pool:
            results = pool.map(self.is_prime, self.numbers)

        self.primes = [
            number
            for number, prime in zip(self.numbers, results)
            if prime
        ]

        return time.perf_counter() - start


if __name__ == "__main__":
    app = PrimeFinder()

    sequential = app.run_sequential()
    print(f"Послідовно: {sequential:.4f}s")
    print(f"Простих чисел: {len(app.primes)}")

    threading_time = app.run_threading()
    print(f"Потоки (Threading): {threading_time:.4f}s")
    print(f"Простих чисел: {len(app.primes)}")

    multiprocessing_time = app.run_multiprocessing()
    print(f"Процеси (Multiprocessing): {multiprocessing_time:.4f}s")
    print(f"Простих чисел: {len(app.primes)}")