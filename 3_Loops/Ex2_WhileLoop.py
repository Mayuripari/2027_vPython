#Syntax

# startNum              #Step1  -> declare start num
#
# while condition:      #step2   -> mention condition using end num
#     while loop body
#     incr/decr stat    #step3    -> incr or decr statement


print("----print num from 1 to 5-----")

# startNum=1
# endNum=5
# incr/decr= incr by 1

num=1
#     6<6
while num<6:     #num<endNum+1
    print(num)     #1 2 3 4 5
    num+=1         #6

print("-----")
num=1
while num<=5:
    print(num)
    num+=1

print("----print num from 100 to 150-----")
i=100
while i<=150:
    print(i)
    i+=1


print("----print any msg multiple times-----")
i=1
#    7<=6
while i<=6:
    print("Hi")     #Hi Hi Hi Hi Hi Hi
    i+=1            #7


print("----print odd num from 1 to 7-----")
i=1
#     9<=7
while i<=7:
    print(i)       #1 3 5 7
    i+=2           #9

print("----print table of 5-----")

i=1
while i<=10:
    print(i*4)
    i+=1


print("----print num from 5 to 1-----")
i=5
#     0>0
while i>0:          #startNum>endNum-1
    print(i)    #5 4 3 2 1
    i-=1        #0

print("-----")

i=5

while i>=1:          #startNum>endNum-1
    print(i)    #5 4 3 2 1
    i-=1        #0

print("---print num from 40 to 15--")
i=40
while i>=15:
    print(i)
    i-=1


print("----print Even num from 10 to 4-----")
num=10
while num>=4:
    print(num)
    num-=2


