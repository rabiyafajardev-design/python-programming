name = input("Ener name: ")
data_limit = float(input("Monthly data limit (GB): "))
usage = float(input("Data used(GB): "))

if data_limit <= 0:
    print("Invalid data limit!")

elif usage < 0:
    print("Invalid data usage!")
else:
    remaining_data = (data_limit - usage)

    extra_data = (usage - data_limit)

    percentage = (usage / data_limit * 100)

    print("Name:", name)

    if usage < data_limit:
        print("Remaining data: ", remaining_data, "GB")

    elif usage == data_limit:
        print("Your data limit is reached!")

    else:
        print("Extra data used: ", extra_data, "GB")

    print("Usage percentage: ", round(percentage , 2), "%")