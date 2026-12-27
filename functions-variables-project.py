def main():
    print("Welcome to the Four Stevens Hotel!")
    rooms = hotel_rooms(input("How many rooms for the night? "))
    visits = hotel_visits(input("how many times have you visited? "))

    cost = rooms * 95
    discount = 100/(visits + 1)

    price = cost - discount
    print(f"Your stay will cost exactly ${price:.2f} with a ${discount:.2f} visit discount applied.")  

def hotel_rooms(room_no):
    return float(room_no)

def hotel_visits(visits_no):
    return float(visits_no)


main()



