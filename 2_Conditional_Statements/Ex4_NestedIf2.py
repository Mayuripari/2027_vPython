

shoppingAmt=8000

#         8000>=500
if shoppingAmt>=500:
    print("Free delivery")
    #         8000>=5000
    if shoppingAmt>=5000:
        print("10% discount applicable")
    else:
        print("No discount")
else:
    print("Rs 50 delivery charges applicable")