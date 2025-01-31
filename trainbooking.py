class trainbooking:
   def __init__ (self, source, destination, available_seats, berth_types, time_slots):
      self.source = source
      self.destination = destination
      self.available_seats = available_seats
      self.berth_types = berth_types
      self.time_slots = time_slots

   def book_ticket(self, num_tickets, berth_choice, time_choice):
       try:
           if num_tickets<=0 or num_tickets>self.available_seats:
               raise ValueError("invalid ticket quantity")
           if not(1<=berth_choice<=len(self.berth_types))or not (1,+time_choice<=len(self.time_slots)):
               raise ValueError("invalid berth or time choice")
           self.available_seats-=num_tickets
           print(f"booking details:{self.source}to{self.destination}\n")
           print(f"berth_type:{self.berth_types[berth_choice-1]}\n time slots:{self.time_choice-1}\n")
           print(f"total tickets:{num_tickets}\n\ntotal cost:₹{1000*num_tickets}")
           print(f"successfully booked{num_tickets}(s)")
       except ValueError as e:
           print(f"Error:{e}")
train=trainbooking("coimbatore","chennai",100,["sleeper","Ac chair","AC sleeper"],["6:00AM","2:00PM","6;00PM","10.00PM"])

try:
    print("\nberths:\n1,sleeper\n2.Ac chair\n3.AC sleeper")
    berth_choice=int(input("choose berth:"))
    print("\ntimes:\n1.6:00AM\n2.00PM\n3.6:00PM\n4.10:00PM")
    time_choice=int(input("\n choose time:"))
    num_tickets=int(input("\n Enter number of tickes:"))
    train.book_tickets(num_tickets, berth_choice, time_choice)
except ValueError:
    print("invalid input!")

