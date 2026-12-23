def solve(numbers):
    values = sorted(set(numbers))
    if len(values) < 2:
        return -1
    return values[-2]
if __name__ == "__main__":
    print(solve([8, 8, 3, 1]))
