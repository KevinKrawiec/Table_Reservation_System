class Restaurant:
    def __init__(self, name, rooms=None):
        self.name = name
        if rooms is None:
            self.rooms = []
        else:
            self.rooms = rooms

    def add_room(self, room_name, places):
        seats = {}
        for number in range(1, places + 1):
            seats[number] = "available"

        room_data = {room_name: seats}
        self.rooms.append(room_data)
        print(f"The {room_name} room with {places} places has been added.")

    def remove_room(self, room_name):
        for room in self.rooms:
            if room_name in room:
                self.rooms.remove(room)
                print(f"The {room_name} room has been deleted.")
                return
        print(f"The {room_name} room doesn't exist.")

    def check_seats(self, room_name):
        for room in self.rooms:
            if room_name in room:
                print(f"Available table in {room_name}: ")
                for k, v in room[room_name].items():
                    if v == 'available':
                        print(f" - {k}")
                return

        print(f"The {room_name} room doesn't exist.")

    def check_reservations(self):
        for room in self.rooms:
            for room_name, seats in room.items():
                for seat_number, status in seats.items():
                    if status != 'available':
                        print(f"{room_name} = {seat_number}: {status}")

    def make_reservation(self, last_name, room_name, table):
        for room in self.rooms:
            if room_name in room:
                if table in room[room_name]:
                    if room[room_name][table] == 'available':
                        room[room_name][table] = last_name
                        print(f"Success, guest {last_name.title()} booked table no.{table} in the {room_name}")
                    else:
                        print(f"Unfortunately, table no. {table} is occupied.")
                else:
                    print(f"There is no table no. {table} in the {room_name}")

                return

        print(f"The {room_name} room doesn't exist.")

    def remove_reservation(self, last_name, room_name):
        for room in self.rooms:
            if room_name in room:
                for k, v in room[room_name].items():
                    if v == last_name:
                        room[room_name][k] = 'available'
                        print(f"Success: Reservation for {last_name} at table number {k} has been canceled.")
                        return

                print(f"Error: No reservation found for name {last_name} in room {room_name}.")
                return

        print(f"The {room_name} room doesn't exist.")

if __name__ == '__main__':
    restaurant_name = input("Enter restaurant name: ")
    my_restaurant = Restaurant(restaurant_name)

    while True:
        print("\n" + "=" * 30)
        print(f"--- RESERVATION SYSTEM: {my_restaurant.name.upper()} ---")
        print("1 = Check available tables")
        print("2 = Reserve a table")
        print("3 = Cancel a reservation")
        print("4 = Check reservations")
        print("Special settings:")
        print("5 = Add a new room")
        print("6 = Remove a room")
        print("=" * 30)

        choice = int(input("Select an option from 1 to 5: "))

        if choice == 1:
            room_name = input("Enter the name of the room: ")
            my_restaurant.check_seats(room_name)

        if choice == 2:
            room_name = input("Enter the name of the room: ")
            guest_name = input("Enter the name of the guest: ")
            table_number = int(input("Enter the number of table: "))
            my_restaurant.make_reservation(guest_name, room_name, table_number)

        if choice == 3:
            room_name = input("Enter the name of the room: ")
            guest_name = input("Enter the name of the guest: ")
            my_restaurant.remove_reservation(guest_name, room_name)

        if choice == 4:
            my_restaurant.check_reservations()

        if choice == 5 or choice == 6:
            print("Attention, you are entering special settings!")

            if choice == 5:
                room_name = input("Enter the name of a new room: ")
                places = int(input("Enter the number of seats will be:"))
                my_restaurant.add_room(room_name, places)

            if choice == 6:
                room_name = input("Enter the name of the room: ")
                my_restaurant.remove_room(room_name)
