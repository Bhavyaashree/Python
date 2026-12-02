#Task 1: Create Constructor

#Create Railway Reservation Class using Constructor

class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number
    ):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number

#Create reservation object

ticket1 = RailwayReservation(
    "Rahul Sharma",
    "Rajdhani Express",
    "A1-21")

#Display reservation details

print(ticket1.passenger_name)
print(ticket1.train_name)
print(ticket1.seat_number)

#Task 2: Handle Multiple Reservation Object

#Create Reservation Class

class Reservation:
    def __init__(
        self,
        passenger_name,seat_number
    ):

        self.passenger_name = passenger_name
        self.seat_number = seat_number

    def display_ticket(self):

        print("Passenger :", self.passenger_name)
        print("Seat Number :", self.seat_number)
        print("-------------------------------------")

#Create multiple reservation objects

ticket1 = Reservation(
    "Rahul Sharma",
    "B1-21")

ticket2 = Reservation(
    "Priya Singh",
    "B1-22")

ticket3 = Reservation(
    "Amit Verma",
    "B1-23")

#Display reservation details

ticket1.display_ticket()
ticket2.display_ticket()
ticket3.display_ticket()


#Task 3: Build Final System & Use Destructor

#Create Railway Reservation Class

class RailwayReservation:
    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number,
        ticket_price):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number
        self.ticket_price = ticket_price
        print("Reservation Created Successfully")

    def display_ticket(self):

        print("=====================================")
        print(" Railway Reservation Ticket ")
        print("=====================================")
        print("Passenger Name :", self.passenger_name)
        print("Train Name :", self.train_name)
        print("Seat Number :", self.seat_number)
        print("Ticket Price :", self.ticket_price)

    def __del__(self):
        print("Reservation Cancelled")

#Create Object

ticket1 = RailwayReservation(
    "Neha Kapoor",
    "Rajdhani Express",
    "A1-25",
    2450)

#Display reservation ticket

ticket1.display_ticket()

#Delete Reservation Object

del ticket1


