
marks=20

if marks>=65:
    print("distinction")
elif marks>=60 and marks<65:    #60-64.99
    print("first class")
elif marks>=50 and marks<60:    #50-59.99
    print("second class")
elif marks>=35 and marks<50:    #35-49.99
    print("pass")
elif marks<35:
    print("fail")