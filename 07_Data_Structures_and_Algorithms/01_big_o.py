"""Big-O: how code slows down as data grows."""


def find_in_list(names, target):
    """O(n): check one by one."""
    for name in names:
        if name == target:
            return True
    return False


def main():
    students = ["Rahim", "Karim", "Sakib", "Anim"]
    print(find_in_list(students, "Anim"))  # True

    # O(1): dict goes directly to the key.
    rolls = {"Rahim": 1, "Karim": 2, "Sakib": 3, "Anim": 4}
    print(rolls["Anim"])  # 4

    # O(n^2): nested loop. n=4 means 4 x 4 = 16 prints.
    n = 4
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    print(count)  # 16


if __name__ == "__main__":
    main()
