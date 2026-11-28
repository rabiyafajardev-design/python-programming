name = input("Enter name: ")
late = int(input("Enter days late: "))

fine = 0

if late <= 0:
    print("No fine: Thank you for returning the book on time!")

else:
    fine = late * 200

    if fine > 500:
        fine = 500

    print("You have a library fine to pay.")

print("Name: ", name)
print("Daya late: ", late)
print("Total fine: ", fine, "RS")