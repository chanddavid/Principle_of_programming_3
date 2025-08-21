#This is assignment 3 of principle of programming course
#In this assignment, I have created a Transportation Logistics System

import re
import datetime


#vehcile class
class Vehicle:
    #constructor to initialize vehicle attribute
    def __init__(self, vehicle_id, vehicle_type, vehicle_capacity):
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type
        self.vehicle_capacity = vehicle_capacity

# customer class
class Customer:
    # constructor to initialize customer attributes
    def __init__(self, customer_id, name, dob, address, phone, email):
        self.customer_id = customer_id
        self.name = name
        self.dob = dob
        self.address = address
        self.phone = phone
        self.email = email

# shipment class
class Shipment:
    # constructor to initialize shipment attribuets
    def __init__(self, shipment_id, origin, destination, weight, vehicle_id, customer_id):
        self.shipment_id = shipment_id
        self.origin = origin
        self.destination = destination
        self.weight = weight
        self.vehicle_id = vehicle_id
        self.customer_id = customer_id
        self.status = "In Transit"
        self.delivery_date = ""

#main class for the transportation logistics system
class TransportationSystem:
    #this is constructor to initialize empty lists for vehicles,customers, shipment, and delivery
    def __init__(self):
        self.vehicles = []
        self.customers = []
        self.shipments = []
        self.delivery = []

    # fleet Management module
    def fleet_management(self):
        while True:
            print("\nFleet Management Module")
            print("1.1 Add a vehicle")
            print("1.2 Update vehicle information")
            print("1.3 Remove a vehicle")
            print("1.4 View all vehicles")
            print("1.5 Quit fleet management\n")

            choice = input("Select an option (1.1 - 1.5): ")

            if choice == "1.1":
                self.add_vehicle()
            elif choice == "1.2":
                self.update_vehicle()
            elif choice == "1.3":
                self.remove_vehicle()
            elif choice == "1.4":
                self.view_vehicles()
            elif choice == "1.5":
                print("Exiting Fleet Management.\n")
                break
            else:
                print("Invalid option. Try again.")

    def add_vehicle(self):
        try:
            print("Form for adding vehicles...\n")
            # vehicle ID validation(3-8 means 3 to 8 characters long)
            while True:
                vehicle_id = input("Enter a Unique Vehicle ID: ")
                if not re.match(r"^[A-Za-z0-9]{3,8}$", vehicle_id):
                    print("Invalid Vehicle ID format. Try again.\n")
                    continue
                if self.search_vehicle(vehicle_id) is not None:
                    print("Vehicle ID already exists. Please try again.\n")
                    continue
                break


            vehicle_type = input("Enter Vehicle Type (Truck, Van, Car etc): ")
            
            while True:
                try:
                    capacity_input = input("Enter Vehicle Capacity: ")
                    capacity = int(capacity_input)
                    if capacity > 0:
                        break
                    else:
                        print("Capacity must be positive. Try again.\n")
                except ValueError:
                    print("Invalid capacity. Enter a positive integer.\n")


            self.vehicles.append(Vehicle(vehicle_id, vehicle_type, capacity))
            print("Vehicle of ID", vehicle_id, "of type", vehicle_type, "with capacity",capacity, "added successfully.\n")
        except Exception as e:
            print("An error occurred during addition of vehicle:", str(e))

    def update_vehicle(self):
        print("Update Vehicle Information:\n")
        vehicle_id = input("Enter Vehicle ID to update: ")
        vehicle = self.search_vehicle(vehicle_id)
        if vehicle is None:
            print("Vehicle ID not found. Please try again.")
            return
        new_type = input("Enter new Vehicle Type: ")
        while True:
            try:
                new_capacity_input = input("Enter new Vehicle capacity: ")
                new_capacity = int(new_capacity_input)

                if new_capacity > 0:
                    break
                else:
                    print("Capacity should be greater than zero. Please try again.")

            except ValueError:
                print("Invalid capacity. Enter a positive integer.\n")

        vehicle.vehicle_type = new_type
        vehicle.vehicle_capacity = new_capacity
        print("Vehicle",vehicle_id, "updated successfully to type", new_type, "with capacity", new_capacity,".\n")

    def remove_vehicle(self):
        print("Removing a vehicle...\n")
        vehicle_id = input("Enter Vehicle ID to remove: ")
        vehicle = self.search_vehicle(vehicle_id)
        if vehicle is None:
            print("Vehicle ID not found. Please try again.")
            return
        confirm = input("Are you sure you want to remove vehicle? (y/n): ")
        if confirm.lower() == "y":
            self.vehicles.remove(vehicle)
            print("Vehicle", vehicle_id, "removed successfully.\n")
        else:
            print("Cancelled the deletion of vehicle.\n")

    def view_vehicles(self):
        print("Listing Vehicles Informations:")
        if len(self.vehicles) == 0:
            print("No vehicles available.\n")
        else:
            print("-------------------------------------------------")
            print("Vehicle ID             Type              Capacity")
            print("-------------------------------------------------")
        
            for v in self.vehicles:
                print(v.vehicle_id,"                ",v.vehicle_type,"                ",v.vehicle_capacity)

        while True:
            cmd = input("Type 'exit' to return: ")
            if cmd.lower() == "exit":
                break

    def search_vehicle(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                return vehicle
        return None



    # customer Management
    def customer_management(self):
        while True:
            print("\nCustomer Management Module")
            print("2.1 Add a customer")
            print("2.2 Update customer information")
            print("2.3 Remove a customer")
            print("2.4 View all customers")
            print("2.5 View a customer's shipments")
            print("2.6 Quit customer management\n")

            choice = input("Select an option (2.1 - 2.6): ")

            if choice == "2.1":
                self.add_customer()
            elif choice == "2.2":
                self.update_customer()
            elif choice == "2.3":
                self.remove_customer()
            elif choice == "2.4":
                self.view_customers()
            elif choice == "2.5":
                self.view_customer_shipments()
            elif choice == "2.6":
                break
            else:
                print("Invalid option. Try again.\n")

    def add_customer(self):
        print("Form to add a customer data...\n")
        while True:
            print("Customer ID format is 3-8 character long")
            customer_id = input("Enter unique Customer ID: ")
            if not re.match(r"^[A-Za-z0-9]{3,8}$", customer_id):
                print("Invalid Customer ID format. Try again.\n")
                continue
            if self.find_customer(customer_id) is not None:
                print("Customer ID already exists. Please try again.\n")
                continue
            break

        name = input("Enter Customer Name: ")

        # DOB validation DD/MM/YYYY and age >= 18
        while True:
            dob = input("Enter date of birth (dd/mm/yyyy): ")

            # Check length and slashes at correct positions
            # i use slicing to extract day, month, year beacause other methods like split() or regex(group) are not taught in this course
            if len(dob) != 10 or dob[2] != '/' or dob[5] != '/':
                print("This format is Invalid. Please us dd/mm/yy format.\n")
                continue

            day_str = dob[0:2]
            month_str = dob[3:5]
            year_str = dob[6:10]

            # Check all parts are digits
            if not (day_str.isdigit() and month_str.isdigit() and year_str.isdigit()):
                print("Invalid date format. Try again.\n")
                continue

            day = int(day_str)
            month = int(month_str)
            year = int(year_str)

            # Validate year
            current_year = datetime.date.today().year
            if year > current_year:
                print("Invalid year. Try again.\n")
                continue

            # Validate month
            if month < 1 or month > 12:
                print("Invalid month. Try again.\n")
                continue

            # Validate day range based on month
            if day < 1 or day > 31:
                print("Invalid day. Try again.\n")
                continue

            # Calculate age
            today = datetime.date.today()

            # Calculate total years
            total_years = today.year - year

            #check_bithday_month
            if (today.month, today.day) < (month, day):
                total_years -= 1


            if total_years < 18:
                print("Customer must be at least 18 years old. Please try again.\n")
                attempts -= 1
                continue
            break

        # Address validation - simple regex for Australian address
        while True:
            print("\n eg NSW 2194\n")
            address = input("Enter your Address: ").upper()
            # Very simple check for state and postcode
            if not re.search(r"\b(NSW|VIC|QLD|SA|WA|TAS|ACT|NT)\b", address):
                print("Address must include valid australian state like NSW 2194. Try again.\n")
                continue
            if not re.search(r"\b\d{4}\b", address):
                print("Address must include 4-digit postcode. Try again.\n")
                continue
            break

        # Contact validation - phone and email
        while True:
            phone = input("Enter customer Phone (10 digits): ")
            email = input("Enter customer Email address: ")

            # Validate phone: exactly 10 digits
            if not re.fullmatch(r"\d{10}", phone):
                print("Invalid phone number. It must be exactly 10 digits.\n")
                continue

            # Validate email: contains @ and ends with .com
            if not re.fullmatch(r"[^@]+@[^@]+\.com", email):
                print("Invalid email format. It must contain '@' and end with '.com'.\n")
                continue
            break

        self.customers.append(Customer(customer_id, name, dob, address, phone,email))

        print("Customer added successfully.")
        print("Customer", name, "added successfully.\n")

    def update_customer(self):
        print("Update Customer Information:\n")
        customer_id = input("Enter Customer ID to update: ")
        customer = self.find_customer(customer_id)
        if customer is None:
            print("Customer ID not found.\n")
            return

        # name update
        name = input("Enter new customer Name: ")

        # DOB validation dd/mm/yyyy and age is greaterthan equals to 18
        attempts = 3
        while attempts > 0:
            dob = input("Enter a New Date of Birth (dd/mm/yyyy): ")
            if len(dob) != 10 or dob[2] != '/' or dob[5] != '/':
                print("This format is Invalid. Please us dd/mm/yy format.\n")
                attempts -= 1
                continue
            
            day_str = dob[0:2] #first two characters are day
            month_str = dob[3:5] # next two characters are month
            year_str = dob[6:10]# last four characters are year

            # then check all parts are digits
            if not (day_str.isdigit() and month_str.isdigit() and year_str.isdigit()):
                print("Invalid date format. Try again.\n")
                attempts -= 1
                continue

            day = int(day_str)
            month = int(month_str)
            year = int(year_str)

            # Validate year
            current_year = datetime.date.today().year
            if year > current_year:
                print("Invalid year. Try again.\n")
                attempts -= 1
                continue

            # Validate month
            if month < 1 or month > 12:
                print("Invalid month. Try again.\n")
                attempts -= 1
                continue

            # Validate day range based on month
            if day < 1 or day > 31:
                print("Invalid day. Try again.\n")
                attempts -= 1
                continue

            # Calculate age
            today = datetime.date.today()

            # Calculate total years
            total_years = today.year - year

            #check_bithday_month
            if (today.month, today.day) < (month, day):
                total_years -= 1


            if total_years < 18:
                print("Customer must be at least 18 years old. Please try again.\n")
                attempts -= 1
                continue
            break

        if attempts == 0:
            print("Failed to update date of birth after 3 attempts.\n")
            return

        # Address validation ,simple regex for Australian address
        attempts = 3
        while attempts > 0:
            print("\n eg NSW 2194\n")
            address = input("Enter new Address: ").upper()
            # Very simple check for state and postcode
            print("\n eg NSW 2194\n")
            if not re.search(r"\b(NSW|VIC|QLD|SA|WA|TAS|ACT|NT)\b", address):
                print("Address must include valid australian state like NSW 2194. Try again.\n")
                attempts -= 1
                continue
            if not re.search(r"\b\d{4}\b", address):
                print("Address must include 4-digit postcode. Try again.\n")
                attempts -= 1
                continue
            break
        if attempts == 0:
            print("Failed to update Address after 3 attempts.\n")
            return

        # Contact validation
        attempts = 3
        while attempts > 0:
            phone = input("Enter Phone (10 digits): ")
            email = input("Enter Email (must contain '@' and end with '.com'): ")

            # Validate phone: exactly 10 digits
            if not re.fullmatch(r"\d{10}", phone):
                print("Invalid phone number. It must be exactly 10 digits.\n")
                attempts -= 1
                continue

            # Validate email: contains '@' and ends with '.com'
            if not re.fullmatch(r"[^@]+@[^@]+\.com", email):
                print("Invalid email format. It must contain '@' and end with '.com'.\n")
                attempts -= 1
                continue
            break
        if attempts == 0:
            print("Failed to update Contact after 3 attempts.\n")
            return

        # apply updates
        customer.name = name
        customer.dob = dob
        customer.address = address
        customer.phone = phone
        customer.email = email
        print("Customer", name, "updated successfully.\n")

    def remove_customer(self):
        print("Removing a Customer...\n")

        customer_id = input("Enter Customer ID to remove: ")
        customer = self.find_customer(customer_id)
        if customer is None:
            print("Customer ID not found. Please try again.")
            return
        confirm = input("Are you sure to remove this customer? (y/n): ")
        if confirm.lower() == "y":
            self.customers.remove(customer)
            print("Customer", customer_id, "removed successfully.\n")
            
        else:
            print("Cancelled the deletion of vehicle.\n")
            

    def view_customers(self):
        print("Viewing all Customers..\n.")
        if len(self.customers) == 0:
            print("No customers available.\n")
        else:
            print("Listing Customer Informations:")
            print("----------------------------------------------------------------------------------------")
            print("Customer ID             Name                  Address                  Phone                  Email")
            print("----------------------------------------------------------------------------------------")
            for c in self.customers:
                print(c.customer_id,"                ",c.name,"                ",c.address,"                ",c.phone,"                ",c.email)
            print
        while True:
            cmd = input("Type 'exit' to return: ")
            if cmd.lower() == "exit":
                break

    def view_customer_shipments(self):
        customer_id = input("Enter Customer ID to view shipments: ")
        customer = self.find_customer(customer_id)
        if customer is None:
            print("Customer ID not found.\n")
            return

        shipments_found = False
        print("Shipments Informations of Customer ID:",customer)
        print("-----------------------------------------------------------------------------------------------------------------------------------------------")
        print("ShipmentID             Origin              Destination              Weight             VehicleID             Status             DeliveryDate")
        print("-----------------------------------------------------------------------------------------------------------------------------------------------")

        for s in self.shipments:
            if s.customer_id == customer_id:
                shipments_found = True
                print(s.shipment_id,"                ",s.origin,"                ",s.destination,"                ",s.weight,"                ",s.vehicle_id,"                ",s.status,"                ",s.delivery_date)
        if not shipments_found:
            print("No shipments found for this customer.\n")

    def find_customer(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None


    #shipment Management
    def shipment_management(self):
        while True:
            print("Shipment Management Module\n")
            # Add shipment management logic here
            print("3.1 Create a new shipment")
            print("3.2 Track a shipment")
            print("3.3 View all shipments")
            print("3.4 Quit shipment management\n")

            choice = input("PLEASE Select an option (3.1 - 3.4): ")

            if choice == "3.1":
                self.create_shipment()
            elif choice == "3.2":
                self.track_shipment()
            elif choice == "3.3":
                self.view_shipments()
            elif choice == "3.4":
                break
            else:
                print("Invalid option. Try again.\n")

    def create_shipment(self):
        print("Form for creating new shipment...\n")

        while True:
            shipment_id = input("Enter a unique Shipment ID: ")
            if not re.match(r"^[A-Za-z0-9]{3,8}$", shipment_id):
                print("Invalid Shipment ID format. Try again.\n")
                continue
            if self.find_shipment(shipment_id) is not None:
                print("Shipment ID already exists. Please try again.\n")
                continue
            break

        origin = input("Enter Origin location: ")
        destination = input("Enter Destination location: ")

        while True:
            try:
                weight = int(input("Enter Weight of product: "))
                if weight <= 0:
                    print("Weight must be positive. Try again.\n")
                    continue
                break
            except:
                print("Invalid weight. Enter a number.\n")

        # Show available vehicles
        if len(self.vehicles) == 0:
            print("No vehicles available. Cannot create shipment.\n")
            return
        print("Available Vehicles IDs:")
        print("-------------------------------------------------")
        print("Vehicle ID             Type              Capacity")
        print("-------------------------------------------------")

        for v in self.vehicles:
                print(v.vehicle_id,"                ",v.vehicle_type,"                ",v.vehicle_capacity)


        while True:
            vehicle_id = input("Select a Vehicle ID from above: ")
            vehicle = self.search_vehicle(vehicle_id)
            if vehicle is None:
                print("Vehicle ID not found. Try again.\n")
                continue
            if vehicle.vehicle_capacity < weight:
                print("Error. The vehicle capacity is less than shipment weight. select other vehicle.\n")
                continue
            break

        while True:
            customer_id = input("Enter Customer ID: ")
            customer = self.find_customer(customer_id)
            if customer is None:
                print("Customer ID not found. Try again.\n")
                continue
            break

        new_shipment = Shipment(shipment_id, origin, destination, weight, vehicle_id, customer_id)
        self.shipments.append(new_shipment)
        print("Shipment of ID", shipment_id, "from", origin, "to", destination, "with weight", weight, "kg assigned to vehicle", vehicle_id, "added successfully.\n")


    def track_shipment(self):
        shipment_id = input("Enter Shipment ID to track: ")
        shipment = self.find_shipment(shipment_id)
        if shipment is None:
            print("Shipment ID not found.\n")
            return
        print("Shipment Status for", shipment_id, "is:", shipment.status)

    def view_shipments(self):
        if len(self.shipments) == 0:
            print("All Shipments listed here:")
        else:
            print("Shipment ID           Origin               Destination          Weight (kg)        Vehicle ID          CustomerID            Status            Delivery Date")
            print("-"*120)

            for s in self.shipments:
                print(s.shipment_id,"                ",s.origin,"                ",s.destination,"                  ",s.weight,"               ",s.vehicle_id,"               ",s.customer_id,"               ",s.status,"               ",s.delivery_date)

        while True:
            cmd = input("Type 'exit' to return: ")
            if cmd.lower() == "exit":
                break

    def find_shipment(self, shipment_id):
        for shipment in self.shipments:
            if shipment.shipment_id == shipment_id:
                return shipment
        return None



    #Delivery Management
    def delivery_management(self):
        while True:
            print("\nDelivery Management Module\n")
            print("4.1 Mark Shipment delivery")
            print("4.2 View delivery status for a shipment")
            print("4.3 Quit delivery management\n")

            choice = input("Select an option (4.1 - 4.3): ")

            if choice == "4.1":
                self.mark_delivery()
            elif choice == "4.2":
                self.view_delivery_status()
            elif choice == "4.3":
                break
            else:
                print("Invalid option. Try again.\n")

    def mark_delivery(self):
        print("Recording a delivery for a shipment...\n")
        shipment_id = input("Enter Shipment ID to mark delivery: ")
        shipment = self.find_shipment(shipment_id)
        if shipment is None:
            print("Shipment ID not found. Please try again.\n")
            return
        if shipment.status == "Delivered":
            print("shipment", shipment_id, "is already marked as Delivered.\n")
            return
        # Mark delivery date/time
        now = datetime.datetime.now()
        shipment.status = "Delivered"
        shipment.delivery_date = now.strftime("%d/%m/%Y %H:%M")
        print("Delivery for shipment", shipment_id, "marked as Delivered successfully.\n")


    def view_delivery_status(self):
        print("Viewing delivery status for a shipment...\n")
        shipment_id = input("Enter shipment ID to view delivery status: ")
        shipment = self.find_shipment(shipment_id)
        if shipment is None:
            print("shipment ID not found. Please try again.\n")
            return
        if shipment.status != "Delivered":
            print("shipment ID not found in delivered shipment. Please try again.\n")
            return
        print("The delivery date and time for shipment", shipment_id, "is:", shipment.delivery_date, ".\n")



    #Main Menu
    def main_menu(self):
        while True:
            print("\nHello, This is the main menu of Transportation system. Please select an option:\n")
            print("1 Fleet Management")
            print("2 Customer Management")
            print("3 Shipment Management")
            print("4 Delivery Management")
            print("0 Quit\n")

            choice = input("Select an option (0-4): ")
            
            if choice == "1":
                print("\nYou have selected Option 1.")
                self.fleet_management()

            elif choice == "2":
                print("\nYou have selected Option 2.")
                self.customer_management()
            
            elif choice == "3":
                print("\nYou have selected Option 3.")
                self.shipment_management()

            elif choice == "4":
                print("\nYou have selected Option 4.")
                self.delivery_management()

            elif choice == "0":
                print("\nYou have selected Option 0.")
                print("Closing the Transportation System. See you later.")
                break
            else:
                print("Invalid option. Try again.")


# Run program
# creating instance/object of the TransportationSystem class
system = TransportationSystem()
system.main_menu()
