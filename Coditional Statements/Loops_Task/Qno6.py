
# Even and odd counter numbers = [12, 7, 9, 20, 33, 48, 51]
#  result = {"even": 0, "odd": 0} 
# Loop through the numbers and add 1 to the right key.
#  Expected: {'even': 3, 'odd': 4}

numbers = [12, 7, 9, 20, 33, 48, 51]

result = {"The even numbers are": 0, "The odd numbers are": 0} 

for i in numbers:
    if i%2 == 0:
        result["The even numbers are"] +=1


    else:
        result["The odd numbers are"] +=1

print(result)
