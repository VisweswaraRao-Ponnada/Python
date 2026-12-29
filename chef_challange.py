"""
Question: Maximise the Tastiness
Chef is making a dish that consists of exactly two ingredients. He has four ingredients A, B, C and D with tastiness a, b, c and d respectively.

He can use either A or B as the first ingredient and either C or D as the second ingredient.

The tastiness of a dish is the sum of the tastiness of its ingredients.

Find the maximum possible tastiness of the dish that Chef can prepare.
Input Format
- The first line contains an integer T, denoting the number of test cases.
- Each test case contains four space-separated integers a, b, c, d.
Output Format
For each test case, print the maximum possible tastiness on a new line.
Constraints
- \(1 \leq T \leq 100\)
- \(1 \leq a,b,c,d \leq 100\)
Sample Input
2
3 5 6 2
16 15 5 4


Sample Output
11
21


Explanation
Test Case 1:

Given:

- a = 3, b = 5, c = 6, d = 2

Possible combinations:
Combination	Tastiness
A + C	3 + 6 = 9
A + D	3 + 2 = 5
B + C	5 + 6 = 11
B + D	5 + 2 = 7
Maximum tastiness = 11 (B + C).

Test Case 2:

Given:

- a = 16, b = 15, c = 5, d = 4

Maximum tastiness = 16 + 5 = 21 (A + C).
"""


t = int(input())

while t > 0:
    a, b, c, d = map(int, input().split())

    ans = max(a, b) + max(c, d)

    print(ans)

    t -= 1
