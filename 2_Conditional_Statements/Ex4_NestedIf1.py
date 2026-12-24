
# syntax

# if condition1:     #outer if
#     outer if  body
#     if condition2:   #Inner/nested if
#         inner/nested if body
#     else:
#         inner/nested else body
# else:
#     outer else body


PEM=300

#  300>=250
if PEM>=250:
    print("Selected in prelim exam")
    print("Preparing for mains exam")
    MEM=450
    # 450>=500
    if MEM>=500:
        print("Selected in mains exam")
    else:
        print("Not selected in mains exam")
else:
    print("Not selected in prelim exam")









