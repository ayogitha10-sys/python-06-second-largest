# 06 · Second largest

Find the second distinct largest number. Return -1 if it is missing.

**Try first** — What will `solve([8, 8, 3, 1])` return? Write your guess before opening the solution.

<details>
<summary>Solution and line-by-line walkthrough</summary>

```python
def solve(numbers):
    values = sorted(set(numbers))
    if len(values) < 2:
        return -1
    return values[-2]
if __name__ == "__main__":
    print(solve([8, 8, 3, 1]))
```

**Returned value** — `3`

1. `def solve(numbers):` — Define a function called solve. Its inputs are numbers.
2. `values = sorted(set(numbers))` — A set removes repeated values. Sorting puts the largest last.
3. `if len(values) < 2:` — Check whether a runner-up exists.
4. `return -1` — Signal that there is no second value.
5. `return values[-2]` — Index -1 is last and -2 is one before it.
6. `if __name__ == "__main__":` — Run the example only when this file is launched directly.
7. `print(solve([8, 8, 3, 1]))` — Call solve with the example values and display what it returns.

</details>

## Practice

1. Predict `solve([4, 4])`.
2. Why remove duplicates before sorting?

<details>
<summary>Check your answers</summary>

1. `-1`
2. Two copies of the maximum could occupy both last positions.

</details>

## Run it

With Python 3.10 or newer, run `python solution.py` in this folder. Change the last line to try your own input. Run `python test_solution.py` to check both examples.

[Original practice link](https://www.geeksforgeeks.org/problems/second-largest3735/1)

This is a standalone learning exercise. Online judges may use a different function signature or input format.
