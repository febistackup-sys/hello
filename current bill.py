name=input("name")
no=int(input("mobile number"))
id=int(input("consumer id"))
unit=int(input("used unit"))
if unit==100:
    print(unit*2)
elif unit<=200:
    print(unit*7)
else:
    print((200*7)+(unit-200)*10)
    

