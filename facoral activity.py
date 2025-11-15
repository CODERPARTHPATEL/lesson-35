def recur_factorial(n):
    if n == 1:
        return n 
    else:
        return n*recur_factorial(n-1)
 
num = int(input("enter a number"))

if num < 0:
    print("sorry,factral dose not exist for numbers")
elif num == 0:
    print("the factoral of 0 is 1")
else:
    print("the factoral of",num, "is", recur_factorial(num))


    