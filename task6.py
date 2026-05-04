t=float(input("Enter ticket price"))
h=float(input("Enter hotel price"))
n=int(input("Enter number of nights"))
s=float(input("Enter total savings"))
total=t+(h*n)
print("total cost:",total)
if s>=total and (s-total)>=200:
    print("status:enough money")
else:
    print("status:shortage of money")