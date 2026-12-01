#Task 1: Create Lambda Function for Fare Discount

#Create lambda function

discount_fare = lambda fare: fare - 200

#Print Result

print("Discounted Fare :", discount_fare(2500))

#Task 2: Apply map() Function for Fare Calculation

#Apply map() function
ticket_fares = [2500,1800,3200]
updated_fares = list(

   map(
       lambda fare: fare + 100,
       ticket_fares))

#Display updated fares

print(updated_fares)

#Task 3: Apply filter() Function for confirmed tickets

#Create reservation status list.

reservation_status = [
    "Confirmed",
    "Waited",
    "Confirmed",
    "RAC"]
#Apply filter() function

confirmed_tickets = list(
    filter(
        lambda status: status == "Confirmed",
        reservation_status))
#Print Output

print(confirmed_tickets)


#Task 4: Combine Passenger and Seat Data Using zip()
#Create Lists

passengers = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]

seats = [
   "B1-21",
   "B1-22",
   "B1-23"]

#Apply zip function
reservation_data = list(
   zip(passengers, seats))

Print Output
print(reservation_data)


#Task 5: Apply enumerate() Function

#Create passenger list
passenger_list = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]
#Apply enumerate() function

for index, passenger in enumerate(passenger_list):
   print(index, passenger)


#Task 6: Process Data Using map() and filter()
#Create fare list

ticket_fares = [2500, 800, 3200, 600]

#Filter valid fares
valid_fares = list(
   filter(
       lambda fare: fare > 1000,
       ticket_fares))
#Apply fare update
final_fares = list(
   map(
       lambda fare: fare + 100,
       valid_fares))

#Task 7: Build Final Functional Reservation Module

#Create reservation list
passengers = ["Rahul", "Priya", "Amit"]
seats = ["S1", "S2", "S3"]
fares = [2500, 1800, 3200]

#Combine reservation data

reservation_data = list(
   zip(passengers, seats, fares))

#Display Final Reservation Report
print("===================================")
print(" Railway Reservation Report ")
print("===================================")

for index, data in enumerate(reservation_data):

   passenger, seat, fare = data

   final_fare = (lambda x: x - 100)(fare)

   print("Reservation ID :", index + 1)
   print("Passenger :", passenger)
   print("Seat :", seat)
   print("Final Fare :", final_fare)
   print("-----------------------------------")






