"""
Minimum number of Flips
In one operation, Chef can choose any index i (1 ≤ i ≤ N) and multiply the element Ai by -1.
Find the minimum number of operations required to make the sum of the array equal to 0. Output-1
if the sum of the array cannot be made 0.

Test cases
Input
4
4
1111
5
1-11-11
6
1-1-1111
2
1-1

Output
2
-1
1
0
"""
# cook your dish here
t=int(input())
while t>0:
    x=int(input())
  
    arr=list(map(int,input().split()))
  
    ones=abs(sum(arr))
  
    if ones%2==0:
       print(ones//2) 
    else:
       print(-1)
    t-=1

