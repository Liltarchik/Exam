import sys


def progression_sum(n):
    if n < 0:
        raise ValueError("n має бути невід’ємним")
        print("Hello World!")
    return n * (3 * n + 1) // 2


if __name__ == "__main__":
    print(progression_sum(int(sys.argv[1])))
