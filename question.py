# write a function to check a input number is prime or composite 
def cheack_num(n,i=2):
    if n<=1  :
        return False
    if i*i>n:
        return True
    if n%i ==0:
        return False
    return cheack_num(n,i+1)

num= int(input("enter a number :"))
if cheack_num(num):
    print("yes ")
else:
    print("no")
    

    