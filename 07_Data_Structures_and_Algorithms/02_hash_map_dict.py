"""Hash Map (dict): fast lookup and counting."""


def count_numbers(numbers):
    """Count how many times each number appears."""
    count = {}
    for number in numbers:
        count[number] = count.get(number, 0) + 1
    return count


def main():
    students = ["Rahim", "Karim", "Sakib", "Anim"]
    print("Anim" in students)  # O(n): checks one by one

    rolls = {"Rahim": 1, "Karim": 2, "Sakib": 3, "Anim": 4}
    print("Anim" in rolls)  # O(1): direct lookup

    numbers = [5, 2, 5, 8, 2, 5, 8]
    print(count_numbers(numbers))  # {5: 3, 2: 2, 8: 2}


if __name__ == "__main__":
    main()
