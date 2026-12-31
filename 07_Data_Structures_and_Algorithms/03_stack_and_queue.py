"""Stack (last in, first out) and Queue (first in, first out)."""

from collections import deque


def main():
    # Stack: like a pile of plates. Last placed comes out first.
    stack = []
    stack.append("page1")
    stack.append("page2")
    stack.append("page3")
    print(stack.pop())  # page3
    print(stack.pop())  # page2
    print(stack)        # ['page1']

    # Queue: like a ticket line. First arrived comes out first.
    queue = deque()
    queue.append("Rahim")
    queue.append("Karim")
    queue.append("Sakib")
    print(queue.popleft())  # Rahim
    print(queue)            # deque(['Karim', 'Sakib'])


if __name__ == "__main__":
    main()
