""""
Pass or Fail
Chef is struggling to pass a certain college course.

The test has a total of N questions, each question carries 3 marks for a correct answer and 
−1 for an incorrect answer. Chef is a risk-averse person so he decided to attempt all the questions. It is known that Chef got 
X questions correct and the rest of them incorrect. For Chef to pass the course he must score at least 
P marks.
""""

# cook your dish here
t=int(input())
while t>0:
    x,y,z=map(int,input().split())
    each=x*3
    crt=y*3
    intc1=x-y
    total=crt-intc1
    if total>=z:
        print("PASS")
    else:
        print("FAIL")
    t-=1
