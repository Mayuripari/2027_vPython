
# Syntax:
# if condition1:
#     # if body
# elif condition2:
#     # elif body
# elif condition3:
#     # else body
# elif condition4:
#     # else body

shoppingAmt=7000

#       3000>=20000
if shoppingAmt>=20000:
    print("You will get 20% discount")
elif shoppingAmt>=10000:    #3000>=10000
    print("You will get 10% discount")
elif shoppingAmt>=5000:     #3000>=5000
    print("You will get 5% discount")
elif shoppingAmt<5000:      #3000>=5000
    print("You will not get any discount")