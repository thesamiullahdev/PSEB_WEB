
#Q2. Long city names cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]
#  Print only the cities with more than 6 letters. 
# Expected: Karachi, Peshawar, Bahawalpur

cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]

for i in cities:
    if len(i)>6:
        print("The city with more than 6 letters are" ,i)
    