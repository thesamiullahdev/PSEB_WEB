
#Q3. Highest and lowest price prices = [450, 1200, 300, 980, 75] 
# Find the highest and lowest price with a loop.
#  Don’t use max() or min().
#  Expected: Highest: 1200, Lowest: 75

prices=[450,1200,300,980,75]

highest_price=prices[0]

lowest_price=prices[0]

for i in prices:
    if i> highest_price:
        highest_price=i

    if i<lowest_price:
        lowest_price=i

print("The Highest Price is",highest_price)
print("The Lowest Price is",lowest_price)

