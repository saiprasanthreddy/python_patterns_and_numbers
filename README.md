# Python Patterns and Numbers

This folder contains Python practice programs for:
- Number logic
- String/number checks
- Star and number patterns

## Folder Contents

### Number Programs
- `amstrong_no.py`
- `Fibonacci_Series.py`
- `prime_number.py`
- `palindrom.py`

### Pattern Programs
- `pascals_tringale_pattern.py`
- `butterfly_pattern.py`
- `diamond_stars.py`
- `left_peramid.py`
- `piramid_stars.py`
- `right-tringle.py`
- `right_star_peramid.py`
- `tringle_multiple.py`

## Requirements
- Python 3.x
- VS Code terminal or command prompt

## Run in VS Code
Open terminal in this folder and run:

```bash
python <file_name>.py
```

Example:

```bash
python pascals_tringale_pattern.py
```

## Working of Number Programs

### `amstrong_no.py`
How it works:
- Takes a 3-digit number.
- Separates digits using `% 10` and `// 10`.
- Adds cube of each digit.
- Compares result with original number.

Example:
```text
Input: 153
Calculation: 1^3 + 5^3 + 3^3 = 153
Output: the number is amstrong
```

### `Fibonacci_Series.py`
How it works:
- Takes number of terms `n`.
- Starts with `a=0`, `b=1`.
- Prints `a`, then updates: `a, b = b, a+b`.

Example:
```text
Input: 7
Output: 0 1 1 2 3 5 8
```

### `prime_number.py`
How it works:
- Takes range `1` to `n`.
- For each number, checks divisibility from `2` to `i-1`.
- Stores prime and non-prime numbers in separate lists.
- Prints both lists and counts.

Example:
```text
Input range: 10
Prime: [0, 2, 3, 5, 7]
Not prime: [0, 1, 4, 6, 8, 9, 10]
```

### `palindrom.py`
How it works:
- Reads text.
- Removes spaces and converts to lowercase.
- Reverses string and compares.

Example:
```text
Input: Madam
Processed: madam
Output: the word is palindrome
```

## Working of Pattern Programs (Picture View)

### `right-tringle.py` (number right triangle)
How it works:
- For row `i`, prints number `i` exactly `i` times.

Sample (`row = 5`):
```text
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
```

### `tringle_multiple.py` (multiplication triangle)
How it works:
- For each row `i`, prints `i*j` for `j=1..i`.

Sample (`row = 5`):
```text
1
2 4
3 6 9
4 8 12 16
5 10 15 20 25
```

### `piramid_stars.py` (star pyramid)
How it works:
- Adds left spaces, then prints stars for each row.

Sample (`row = 5`):
```text
    *
   * *
  * * *
 * * * *
* * * * *
```

### `left_peramid.py` (diamond-like left aligned)
How it works:
- Prints top half increasing stars.
- Prints bottom half decreasing stars.

Sample (`row = 4`):
```text
      *
    * *
  * * *
* * * *
  * * *
    * *
      *
```

### `right_star_peramid.py` (hourglass triangle)
How it works:
- Prints increasing right triangle.
- Then prints decreasing right triangle.

Sample (`row = 5`):
```text
*
* *
* * *
* * * *
* * * * *
* * * *
* * *
* *
*
```

### `diamond_stars.py`
How it works:
- Upper half: spaces decrease, stars increase.
- Lower half: spaces increase, stars decrease.

Sample (`row = 5`):
```text
    *
   * *
  * * *
 * * * *
* * * * *
 * * * *
  * * *
   * *
    *
```

### `butterfly_pattern.py`
How it works:
- Upper half: left stars + middle spaces + right stars.
- Lower half mirrors it.

Sample (`row = 4`):
```text
*      *
**    **
***  ***
********
***  ***
**    **
*      *
```

### `pascals_tringale_pattern.py`
How it works:
- Uses combination formula `nCr = n! / (r!(n-r)!)`.
- Prints each row values of Pascal's Triangle.

Sample (`rows = 5`):
```text
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

## Notes
- Current file names are kept as in your project (for example: `tringle`, `peramid`, `amstrong`).
- You can rename them later for standard spelling if needed.
