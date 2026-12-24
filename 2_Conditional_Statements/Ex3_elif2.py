

shoppingAmt=8000

#     8000>=20000
if shoppingAmt>=20000:
    print("You will get 20% discount")
    #        8000>=10000  and       15000<20000
elif shoppingAmt>=10000 and shoppingAmt<20000:
    print("You will get 10% discount")
       #   8000 >=5000 and 8000<10000
elif shoppingAmt>=5000 and shoppingAmt<10000:
    print("You will get 5% discount")
elif shoppingAmt<5000:
    print("You will not get any discount")


 # true and true = true
 # true and false = false
 # false and true = false
 # false and false = false