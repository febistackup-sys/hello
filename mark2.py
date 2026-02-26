a=input("name")
b=int(input("class"))
mark=int(input("malayalam"))
if mark>95:
    print("A+")
elif mark>90 <95:
    print("A")
elif mark>85 <89:
    print("B+")
elif mark>80 <84:
    print("B")
elif mark>75 <79:
    print("C+")
elif mark>70 <74:
    print("c")
elif mark>65 <69:
    print("D+")
elif mark>60 <64:
    print("D")
else:
    print("fail")
if mark>65:
    print("eligible")
else:
    print("not eligible")
