units=int(input("enter the electricity unit consumed:"))
if units <=100:
    bill=units*2
elif units<=200:
    bill=(100*2)+(units-100)*3
elif units<=300:
    bill=(100*2)+(100*3)+(units-200)*5
elif units<=400:
    bill=(100*2)+(100*3)+(200*5)+(units-300)*7
else:
    bill=(100*2)+(100*3)+(200*5)+(400*7)+(units-400)*8
print("electricity consumption:",units,"units")
print("total electricity bill :Rs.",bill)    


