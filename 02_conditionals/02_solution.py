age=int(input("enter your age"))
day=input("enter the day")

# if age<18:
#     if day=="wed":
#         print("prize is 6")
#     else:
#         print("priz is 8")
# else:
#     if day=="wed":
#         print("prize is 16")
#     else:
#         print("prize is 18")        

price=12 if age>=18 else 8
price=price-2 if day=="wed" else price
print(price)
