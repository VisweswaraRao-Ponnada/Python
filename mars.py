""""
Test Score
In a test, there are N problems, each carrying X marks.
In each problem, Chef either received X marks or 0 marks.

Determine whether is it possible for Chef to achieve exactly Y marks.
""""
"""
Sample 1:
Input
Output
5
1 8 4
3 6 12
4 5 0
10 10 100
8 5 36
NO
YES
YES
YES
NO

Explanation:

Test case 1: There is no way for Chef to score exactly 4 marks.

Test case 2: Chef can score 12 marks by receiving 6 marks in 2 problems and 0 marks in 1 problem.

Test case 3: Chef can score 0 marks by receiving 0 marks in each of the 4 problems.

Test case 4: Chef can score 100 marks by receiving 10 marks in each of the 10 problems.

Test case 5: There is no way for Chef to score exactly 36 marks.
"""
t = int(input())

while t > 0:
    x, y, z = map(int, input().split())

    if z % y == 0 and z // y <= x:
        print("YES")
    else:
        print("NO")

    t -= 1
