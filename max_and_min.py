"""
Three numbers A, B and C are the inputs. Write a program to find second largest among them.

Note: Duplicates are handled naturally — if two numbers are equal and largest, the second largest is that same value (as in the median definition).
""""
t=int(input())

while t>0:
 x,y,z=map(int, input().split())
 
 import numpy as np 
 a=np.array([x,y,z])
 a.sort()
 
 print(a[1])
 t-=1

# find the max and minimum number
# cook your dish here
t = int(input())

while t > 0:
    x, y, z = map(int, input().split())

    print(max(x, y, z))

    t -= 1

#Three numbers A, B and C are the inputs. Write a program to find second largest among them.
t = int(input())

while t > 0:
    x, y, z = map(int, input().split())

    a = [x, y, z]
    a.sort()

    print(a[1])

    t -= 1
