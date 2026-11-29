
#Q4. Even multiples of 7 
# Use a loop to go through the table of 7 (7 to 70) and print only the even results.
#  Expected: 14 28 42 56 70

for i in range(1,11):
    result=i*7

    if i%2 == 0 :
        print("The even number in table of 7 is",result)
    if i%2 !=0   :
        print("The odd number in table of 7 is",result)

