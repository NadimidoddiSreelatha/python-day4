"""
n=int(input())
for i in range(1,n+1):
    if i==1 or i==n:
        print(" "*(n-i)+"* "*i)
    else:
        print(" "*(n-i)+"*"+" "*(2*i-3)+"*")
"""










""""             i    spaces        string
        1        1         4          1
       1 2       2         3          1 2  
      1   3      3         2          1   3  
     1     4     4         1          1     4
    1 2 3 4 5    5         0          1 2 3 4 5 

if i==i or i==n:
    str=""
    for j in range(1,i+1):
        str+=str(j)+" "
        print(" "*(n-i)+str)
else:
    str1=""
    for k in range(1,i+1):
        if k==1 or k==i:
            str1+=str(k)+" "
        else:
            str1+=" "+" "
        print(" "*(n-i)+str1)
        
"""
"""
n=int(input())
for i in range(1,n+1):
    if i==1 or i==n:
        str1=""
        for j in range(1,i+1):
            str1+=str(j)+" "
        print(" "*(n-i)+str1)
    else:
        str2=""
        for k in range(1,i+1):
            if k==1 or k==i:
                str2+=str(k)+" "
            else:
                str2+=" "+" "
        print(" "*(n-i)+str2)
  
"""

#check whether given no is armstrong or not?
n=int(input())
sum=0
s=str(n)
temp=len(s)
for i in s:
    sum+=int(i)**temp
if sum == n:
    print("Armstrong")
else:
    print("Not armstrong")
    
 














