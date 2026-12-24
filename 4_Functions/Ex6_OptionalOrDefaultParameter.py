
print("----Ex6: Optional Or Default Parameter-----")

def studentInfo(name, age=10):     #age=10 -> default/optional parameter
    print("Student Name: ",name)
    print("Student Age: ",age)


studentInfo("amol")
print("--")
studentInfo("ganesh",20)
print("--")
studentInfo("mahesh",30)
print("--")
studentInfo("rahul")


print("---------------")

def studentInfo1(name="amol", age=5):     #name="amol", age=5 -> default/optional parameter
    print("Student Name: ",name)
    print("Student Age: ",age)


studentInfo1()
print("--")
studentInfo1("rahul")
print("--")
studentInfo1("mahesh",30)

