"""
Cyclic Quadrilateral
You are given the sizes of angles of a simple quadrilateral (in degrees) A, B, C and D, in some order along its perimeter. Determine whether the quadrilateral is cyclic.
Note: A quadrilateral is cyclic if and only if the sum of opposite angles is 180 degress
"""
x=int(input())
while x>0:
    a,b,c,d=map(int,input().split())
    op1=a+c 
    op2=b+d 
    if((op1&op2)==180):
        print("YES")
    else:
        print("NO")
    
    
    x-=1
