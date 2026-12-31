"""Heap / Priority Queue: smallest (most urgent) always on top."""

import heapq


def main():
    numbers = [50, 10, 80, 30]
    heapq.heapify(numbers)
    print(numbers[0])              # 10 (smallest, on top)
    print(heapq.heappop(numbers))  # 10
    print(heapq.heappop(numbers))  # 30

    heapq.heappush(numbers, 5)
    print(heapq.heappop(numbers))  # 5 (new smallest comes out first)

    # Real work: urgent tasks first. Small priority number = more urgent.
    tasks = []
    heapq.heappush(tasks, (3, "Make video"))
    heapq.heappush(tasks, (1, "Exam study"))
    heapq.heappush(tasks, (2, "English practice"))

    while tasks:
        priority, name = heapq.heappop(tasks)
        print(priority, name)


if __name__ == "__main__":
    main()
