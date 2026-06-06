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