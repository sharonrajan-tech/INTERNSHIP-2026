print("community pool safety system")
t=float(input("Enter water temperature"))
c=float(input("Enter cholrine level(1.0-10.0):"))
ts=t>25
cs=3.0>=c<=7.0
if t>25 and 3.0>=c<=7.0:
    print("Result:SAFE:")
else:
    print("Result:DANGER")
    if t<=25:
        print("water is too cold")
    if c<3.0 or c>7.0:
            print("chlorine level is unbalanced")