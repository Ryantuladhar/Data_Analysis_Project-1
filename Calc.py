rent=int(input("Enter your flat rent: "))
food=int(input("Enter the amt of food order"))
elec=int( input("Enter the amt of electricity bill: "))
charge_per_unit=int(input("Enter the charge per unit of electricity: "))
person=int(input("Number of people staying in the flat: "))
total_elec= elec*charge_per_unit
total= rent+food+total_elec
per_person=total/person

print(f" Total amount to be paid is: {total}")
print(f"After dividing the total amount among {person} people, each person has to pay: {per_person}")
List= [ "hey", "hello", "hi", "bye" ]
for i in List:
    print(len(i))