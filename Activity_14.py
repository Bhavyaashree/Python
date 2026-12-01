#Task 1: Create Class and Object

#Create a class

class Train:
    train_name = "Rajdhani Express"
    source_station = "Mumbai"
    destination_station = "Delhi"
#Create an Object for Class

train1 = Train()

#Display Details

print("Train Name :", train1.train_name)
print("Source Station :", train.source_station)
print("Destination Station :", train.destination_station)


#Task 2: Add Attributes and Methods

#Add Method and Attributes in Class

class Passenger:

    passenger_name = "Rahul Sharma"
    seat_number = "B1-21"

    def display_ticket(self):

        print("Passenger Name :", self.passenger_name)
        print("Seat Number :", self.seat_number)
        print("Reservation Confirmed")

#Create Object for Class

passenger1 = Passenger()


#Call Class Method

passenger1.display_ticket()

#Task 3: Handle Multiple Reservation Using Object

#Create Reservation class

class Reservation:

   train_name = "Shatabdi Express"

   def reservation_status(self):
   print("Reservation Confirmed")


#Create multiple reservation objects

ticket1 = Reservation()
ticket2 = Reservation()

#Access object details
print(ticket1.train_name)
ticket1.reservation_status()

print(ticket2.train_name)
ticket2.reservation_status()


#Task 4: Build Final Reservation System

#Create Railway Reservation class
class RailwayReservation:

   train_name = "Rajdhani Express"
   passenger_name = "Priya Singh"
   seat_number = "A1-21"
   ticket_price = 2450

   def display_ticket(self):

       print("===================================")
       print(" Railway Reservation Ticket ")
       print("===================================")
       print("Passenger Name :", self.passenger_name)
       print("Train Name :", self.train_name)
       print("Seat Number :", self.seat_number)
       print("Ticket Price :", self.ticket_price)
       print("Reservation Status : Confirmed")

#Create Object
ticket = RailwayReservation()

#Call Method
ticket.display_ticket()
