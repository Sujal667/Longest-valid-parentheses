# Longest Valid Parentheses

Given a string containing just the characters `(` and `)`, this program finds the length of the longest valid (well-formed) parentheses substring.

## Problem

**Input:** A string `s` containing only `'('` and `')'`
**Output:** The length of the longest valid parentheses substring

### Examples

```
Input:  s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()"

Input:  s = ")()())"
Output: 4
Explanation: The longest valid parentheses substring is "()()"

Input:  s = ""
Output: 0
```

## Approach

Uses a stack to keep track of indices of unmatched parentheses.

1. Push the index of every `'('` onto the stack.
2. When a `')'` is seen:
   - If the top of the stack is a matching `'('`, pop it — a valid pair is found. Calculate the length of the valid substring using the new top of the stack as the boundary.
   - If there's no match, push the index of this `')'` instead, since it marks a point where no valid substring can extend past.
3. Keep track of the maximum length found throughout.

## Complexity

- **Time:** O(n) — single pass through the string
- **Space:** O(n) — worst case, the stack holds all indices

## Usage

```bash
python longest_valid_parentheses.py
```

## Constraints

- `0 <= s.length <= 3 * 10^4`
- `s[i]` is `'('` or `')'`
