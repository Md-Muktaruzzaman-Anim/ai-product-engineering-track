"""Recursion and Tree: a function calling itself on a smaller problem."""


def total(n):
    """Sum of 1..n. Base case: n == 0 returns 0."""
    if n == 0:
        return 0
    return n + total(n - 1)


def countdown(n):
    if n == 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)


def show(box):
    """Print a tree: box inside box."""
    print(box["name"])
    for small in box["inside"]:
        show(small)


def main():
    print(total(4))  # 10
    countdown(3)     # 3, 2, 1, Done

    tree = {
        "name": "Big Box",
        "inside": [
            {"name": "Small Box 1", "inside": []},
            {"name": "Small Box 2", "inside": []},
        ],
    }
    show(tree)


if __name__ == "__main__":
    main()
