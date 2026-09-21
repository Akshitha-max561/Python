## calculate factorial number using recursion function

def factorial_number(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * factorial_number(n-1)

print(factorial_number(5));