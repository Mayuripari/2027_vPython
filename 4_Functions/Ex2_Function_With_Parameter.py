
print("-------Ex2: Function With Parameter--------")


# 2 int parameter function
def add(num1, num2):   #num1=10, num2=20
    num3=num1+num2  #10+20=30
    print(num3)

add(10,20)
add(50,60)
add(2,3)

print("-----")

def mult(num1, num2):
    print(num1*num2)

mult(3,4)
mult(6,7)


print("------")

def findSquareOfNum(num):
    print(num*num)

findSquareOfNum(5)
findSquareOfNum(4)


print("----")

def printStudentName(studentName):
    print("Student Name: ",studentName)

printStudentName("Amol")
printStudentName("Sweety")

print("---")

def studentInf(name,rollNum,grade,per):
    print("Student Name: ",name)
    print("Student Roll Num: ",rollNum)
    print("Student Grade: ",grade)
    print("Student Percentage: ",per)


studentInf("Amol",101, "A",78.5)
print("--")
studentInf("Rahul",102,"B",61.2)


