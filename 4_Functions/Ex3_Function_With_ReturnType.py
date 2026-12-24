print("---Ex3.1: Function With Return type(Single value)-----")

#function with return type
def add(num1, num2):
    num3=num1+num2
    return num3

def squareOfNum(num):
    square=num*num
    return square


#Apr1
n1=add(2,3)
print(n1)

#Apr2
print(add(2,3))

print("-----------")

n2=squareOfNum(n1)  #n1=5
print(n2)

print(squareOfNum(n1))

# 2+3=5
# 5*5=25


print("--------")


def studentName():
    name="Shubhangi"
    return name

s1=studentName()
print(s1)

print("--")

print(studentName())


print("------Ex3.2 Function With Return type(multiple value)-------------")

def arithmaticOperation(n1, n2):
    add=n1+n2   #2+3=5
    mult=n1*n2  #2*3=6
    return  add, mult    #5, 6


n3,n4=arithmaticOperation(2,3)
print(n3)
print(n4)

print("---")

print(arithmaticOperation(4,5))


print("---------")

def getName():
    fn="abc"
    ln="xyz"
    return fn, ln

s1,s2=getName()
print(s1)
print(s2)

