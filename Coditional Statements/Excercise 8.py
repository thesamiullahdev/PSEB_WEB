
billAmount = int (input("Enter billing amount:"))

discount = 0

if billAmount >= 5000:
    discount + billAmount *0.10
elif billAmount >= 2000 and billAmount<= 4999:
    discount = billAmount*0.05
else :
    discount=0

print(f"Your billing amount is {billAmount}\nYou'r discount is {discount}\nYour Net Payable amount is {billAmount-discount}")
