"""Sorting with sorted() and key: say what to sort by."""


def main():
    numbers = [50, 10, 80, 30]
    print(sorted(numbers))                 # [10, 30, 50, 80]
    print(sorted(numbers, reverse=True))   # [80, 50, 30, 10]
    print(numbers)                         # original unchanged

    # Sort students by marks (index 1).
    students = [("Rahim", 80), ("Karim", 60), ("Sakib", 90)]
    print(sorted(students, key=lambda s: s[1]))
    print(sorted(students, key=lambda s: s[1], reverse=True))

    # Sort names by length.
    names = ["Sakib", "Anim", "Karim"]
    print(sorted(names))            # alphabetical
    print(sorted(names, key=len))   # by length

    # Real work: sort videos by views, highest first.
    videos = [
        {"title": "AI Tool", "views": 500},
        {"title": "GitHub Repo", "views": 2000},
        {"title": "Prompt Trick", "views": 800},
    ]
    best = sorted(videos, key=lambda v: v["views"], reverse=True)
    for video in best:
        print(video["title"], video["views"])


if __name__ == "__main__":
    main()
