
from datetime import datetime, date

from dao.customer_service import CustomerService
from dao.flight_service import FlightService
from dao.hotel_service import HotelService
from dao.tour_service import TourService
from dao.booking_service import BookingService
from dao.payment_service import PaymentService
from dao.report_service import ReportService

from entity.customer import Customer
from entity.flight import Flight
from entity.hotel import Hotel
from entity.tour import Tour


class TravelMateApp:

    def __init__(self):
        self.customer_service = CustomerService()
        self.flight_service = FlightService()
        self.hotel_service = HotelService()
        self.tour_service = TourService()
        self.booking_service = BookingService()
        self.payment_service = PaymentService()
        self.report_service = ReportService()

    # ================= MAIN MENU =================

    def display_menu(self):
        print("\n========== TRAVELMATE ==========")
        print("1. Customer Management")
        print("2. Flight Management")
        print("3. Hotel Management")
        print("4. Tour Management")
        print("5. Booking Management")
        print("6. Payment Management")
        print("7. Reports")
        print("8. Exit")
        print("================================")

    # ================= CUSTOMER MANAGEMENT =================

    def customer_menu(self):
        while True:
            print("\n====== CUSTOMER MANAGEMENT ======")
            print("1. Add Customer")
            print("2. View All Customers")
            print("3. Search Customer")
            print("4. Update Customer")
            print("5. Delete Customer")
            print("6. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    customer = Customer(
                        first_name=input("First Name: ").strip(),
                        last_name=input("Last Name: ").strip(),
                        email=input("Email: ").strip(),
                        passport_number=input("Passport Number: ").strip()
                    )
                    customer_id = self.customer_service.add_customer(customer)
                    print(f"Customer added successfully. ID: {customer_id}")

                elif choice == "2":
                    customers = self.customer_service.get_all_customers()
                    if not customers:
                        print("No customers found.")
                    for customer in customers:
                        print(customer)

                elif choice == "3":
                    customer_id = int(input("Customer ID: "))
                    customer = self.customer_service.get_customer_by_id(
                        customer_id
                    )
                    print(customer if customer else "Customer not found.")

                elif choice == "4":
                    customer_id = int(input("Customer ID: "))
                    existing = self.customer_service.get_customer_by_id(
                        customer_id
                    )

                    if existing is None:
                        print("Customer not found.")
                        continue

                    customer = Customer(
                        customer_id=customer_id,
                        first_name=input("First Name: ").strip(),
                        last_name=input("Last Name: ").strip(),
                        email=input("Email: ").strip(),
                        passport_number=input("Passport Number: ").strip()
                    )

                    result = self.customer_service.update_customer(customer)
                    print("Customer updated." if result else "Update failed.")

                elif choice == "5":
                    customer_id = int(input("Customer ID: "))
                    result = self.customer_service.delete_customer(
                        customer_id
                    )
                    print("Customer deleted." if result else "Customer not found.")

                elif choice == "6":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    # ================= FLIGHT MANAGEMENT =================

    def flight_menu(self):
        while True:
            print("\n====== FLIGHT MANAGEMENT ======")
            print("1. Add Flight")
            print("2. View All Flights")
            print("3. Search Flight")
            print("4. Update Flight")
            print("5. Delete Flight")
            print("6. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    flight = Flight(
                        flight_number=input("Flight Number: ").strip(),
                        origin=input("Origin: ").strip(),
                        destination=input("Destination: ").strip(),
                        departure_time=datetime.strptime(
                            input("Departure Time (YYYY-MM-DD HH:MM:SS): "),
                            "%Y-%m-%d %H:%M:%S"
                        ),
                        seats_available=int(input("Available Seats: ")),
                        price=float(input("Ticket Price: "))
                    )
                    flight_id = self.flight_service.add_flight(flight)
                    print(f"Flight added successfully. ID: {flight_id}")

                elif choice == "2":
                    flights = self.flight_service.get_all_flights()
                    if not flights:
                        print("No flights found.")
                    for flight in flights:
                        print(flight)

                elif choice == "3":
                    flight_id = int(input("Flight ID: "))
                    flight = self.flight_service.get_flight_by_id(flight_id)
                    print(flight if flight else "Flight not found.")

                elif choice == "4":
                    flight_id = int(input("Flight ID: "))
                    existing = self.flight_service.get_flight_by_id(flight_id)

                    if existing is None:
                        print("Flight not found.")
                        continue

                    flight = Flight(
                        flight_id=flight_id,
                        flight_number=input("Flight Number: ").strip(),
                        origin=input("Origin: ").strip(),
                        destination=input("Destination: ").strip(),
                        departure_time=datetime.strptime(
                            input("Departure Time (YYYY-MM-DD HH:MM:SS): "),
                            "%Y-%m-%d %H:%M:%S"
                        ),
                        seats_available=int(input("Available Seats: ")),
                        price=float(input("Ticket Price: "))
                    )

                    result = self.flight_service.update_flight(flight)
                    print("Flight updated." if result else "Update failed.")

                elif choice == "5":
                    flight_id = int(input("Flight ID: "))
                    result = self.flight_service.delete_flight(flight_id)
                    print("Flight deleted." if result else "Flight not found.")

                elif choice == "6":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    # ================= HOTEL MANAGEMENT =================

    def hotel_menu(self):
        while True:
            print("\n====== HOTEL MANAGEMENT ======")
            print("1. Add Hotel")
            print("2. View All Hotels")
            print("3. Search Hotel")
            print("4. Update Hotel")
            print("5. Delete Hotel")
            print("6. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    hotel = Hotel(
                        hotel_name=input("Hotel Name: ").strip(),
                        city=input("City: ").strip(),
                        rooms_available=int(input("Available Rooms: ")),
                        price_per_night=float(input("Price Per Night: "))
                    )
                    hotel_id = self.hotel_service.add_hotel(hotel)
                    print(f"Hotel added successfully. ID: {hotel_id}")

                elif choice == "2":
                    hotels = self.hotel_service.get_all_hotels()
                    if not hotels:
                        print("No hotels found.")
                    for hotel in hotels:
                        print(hotel)

                elif choice == "3":
                    hotel_id = int(input("Hotel ID: "))
                    hotel = self.hotel_service.get_hotel_by_id(hotel_id)
                    print(hotel if hotel else "Hotel not found.")

                elif choice == "4":
                    hotel_id = int(input("Hotel ID: "))
                    existing = self.hotel_service.get_hotel_by_id(hotel_id)

                    if existing is None:
                        print("Hotel not found.")
                        continue

                    hotel = Hotel(
                        hotel_id=hotel_id,
                        hotel_name=input("Hotel Name: ").strip(),
                        city=input("City: ").strip(),
                        rooms_available=int(input("Available Rooms: ")),
                        price_per_night=float(input("Price Per Night: "))
                    )

                    result = self.hotel_service.update_hotel(hotel)
                    print("Hotel updated." if result else "Update failed.")

                elif choice == "5":
                    hotel_id = int(input("Hotel ID: "))
                    result = self.hotel_service.delete_hotel(hotel_id)
                    print("Hotel deleted." if result else "Hotel not found.")

                elif choice == "6":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    # ================= TOUR MANAGEMENT =================

    def tour_menu(self):
        while True:
            print("\n====== TOUR MANAGEMENT ======")
            print("1. Add Tour")
            print("2. View All Tours")
            print("3. Search Tour")
            print("4. Update Tour")
            print("5. Delete Tour")
            print("6. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    tour = Tour(
                        tour_name=input("Tour Name: ").strip(),
                        city=input("City: ").strip(),
                        slots_available=int(input("Available Slots: ")),
                        price=float(input("Tour Price: "))
                    )
                    tour_id = self.tour_service.add_tour(tour)
                    print(f"Tour added successfully. ID: {tour_id}")

                elif choice == "2":
                    tours = self.tour_service.get_all_tours()
                    if not tours:
                        print("No tours found.")
                    for tour in tours:
                        print(tour)

                elif choice == "3":
                    tour_id = int(input("Tour ID: "))
                    tour = self.tour_service.get_tour_by_id(tour_id)
                    print(tour if tour else "Tour not found.")

                elif choice == "4":
                    tour_id = int(input("Tour ID: "))
                    existing = self.tour_service.get_tour_by_id(tour_id)

                    if existing is None:
                        print("Tour not found.")
                        continue

                    tour = Tour(
                        tour_id=tour_id,
                        tour_name=input("Tour Name: ").strip(),
                        city=input("City: ").strip(),
                        slots_available=int(input("Available Slots: ")),
                        price=float(input("Tour Price: "))
                    )

                    result = self.tour_service.update_tour(tour)
                    print("Tour updated." if result else "Update failed.")

                elif choice == "5":
                    tour_id = int(input("Tour ID: "))
                    result = self.tour_service.delete_tour(tour_id)
                    print("Tour deleted." if result else "Tour not found.")

                elif choice == "6":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    # ================= BOOKING MANAGEMENT =================

    def booking_menu(self):
        while True:
            print("\n====== BOOKING MANAGEMENT ======")
            print("1. Create Booking")
            print("2. View Booking by ID")
            print("3. View Customer Bookings")
            print("4. Cancel Booking")
            print("5. View Booking Itinerary")
            print("6. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.create_booking()

                elif choice == "2":
                    booking_id = int(input("Booking ID: "))
                    print(
                        self.booking_service.get_booking_by_id(booking_id)
                    )

                elif choice == "3":
                    customer_id = int(input("Customer ID: "))
                    bookings = self.booking_service.get_bookings_by_customer(
                        customer_id
                    )

                    if not bookings:
                        print("No bookings found.")

                    for booking in bookings:
                        print(booking)

                elif choice == "4":
                    booking_id = int(input("Booking ID: "))
                    result = self.booking_service.cancel_booking(booking_id)
                    print(result)

                elif choice == "5":
                    booking_id = int(input("Booking ID: "))
                    itinerary = self.booking_service.get_booking_itinerary(
                        booking_id
                    )
                    print(itinerary)

                elif choice == "6":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    def create_booking(self):
        print("\n1. Flight")
        print("2. Hotel")
        print("3. Tour")

        booking_choice = input("Select booking type: ").strip()

        booking_types = {
            "1": "Flight",
            "2": "Hotel",
            "3": "Tour"
        }

        booking_type = booking_types.get(booking_choice)

        if booking_type is None:
            print("Invalid booking type.")
            return

        customer_id = int(input("Customer ID: "))
        reference_id = int(input(f"{booking_type} ID: "))

        booking_date_input = input(
            "Booking Date (YYYY-MM-DD, Enter for today): "
        ).strip()

        booking_date = (
            datetime.strptime(booking_date_input, "%Y-%m-%d").date()
            if booking_date_input else date.today()
        )

        booking_data = {
            "customer_id": customer_id,
            "booking_type": booking_type,
            "reference_id": reference_id,
            "booking_date": booking_date
        }

        booking_id = self.booking_service.create_booking(booking_data)
        print(f"Booking created successfully. ID: {booking_id}")

    # ================= PAYMENT MANAGEMENT =================

    def payment_menu(self):
        while True:
            print("\n====== PAYMENT MANAGEMENT ======")
            print("1. Process Payment")
            print("2. View Payment by ID")
            print("3. View Payments by Booking")
            print("4. Verify Payment")
            print("5. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.process_payment()

                elif choice == "2":
                    payment_id = int(input("Payment ID: "))
                    payment = self.payment_service.get_payment_by_id(
                        payment_id
                    )
                    print(payment if payment else "Payment not found.")

                elif choice == "3":
                    booking_id = int(input("Booking ID: "))
                    payments = self.payment_service.get_payment_by_booking(
                        booking_id
                    )

                    if not payments:
                        print("No payments found.")

                    for payment in payments:
                        print(payment)

                elif choice == "4":
                    booking_id = int(input("Booking ID: "))
                    amount = float(input("Booking Amount: "))

                    result = self.payment_service.verify_payment(
                        booking_id,
                        amount
                    )

                    print(
                        "Payment verified successfully."
                        if result else "Payment not found or amount not fully paid."
                    )

                elif choice == "5":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    def process_payment(self):
        booking_id = int(input("Booking ID: "))
        amount = float(input("Payment Amount: "))
        payment_method = input("Payment Method: ").strip()

        payment_data = {
            "booking_id": booking_id,
            "amount": amount,
            "payment_method": payment_method
        }

        payment_id = self.payment_service.process_payment(payment_data)
        print(f"Payment processed successfully. Payment ID: {payment_id}")

    # ================= REPORTS =================

    def reports_menu(self):
        while True:
            print("\n========== TRAVELMATE REPORTS ==========")
            print("1. Most Popular Destinations")
            print("2. Upcoming Customer Itinerary")
            print("3. Monthly Booking Revenue")
            print("4. Low Inventory Alerts")
            print("5. Cancellation Rate by Type")
            print("6. Top Spending Customers")
            print("7. Back")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    result = self.report_service.get_most_popular_destinations()
                    self.display_report(result)

                elif choice == "2":
                    customer_id = int(input("Customer ID: "))
                    result = self.report_service.get_upcoming_itinerary_by_customer(
                        customer_id
                    )
                    self.display_report(result)

                elif choice == "3":
                    result = self.report_service.get_monthly_booking_revenue()
                    self.display_report(result)

                elif choice == "4":
                    result = self.report_service.get_low_inventory_alerts()
                    self.display_report(result)

                elif choice == "5":
                    result = self.report_service.get_cancellation_rate_by_type()
                    self.display_report(result)

                elif choice == "6":
                    result = self.report_service.get_top_spending_customers()
                    self.display_report(result)

                elif choice == "7":
                    break

                else:
                    print("Invalid choice.")

            except Exception as error:
                print(f"Error: {error}")

    @staticmethod
    def display_report(result):
        if not result:
            print("No report data available.")
            return

        print("\n========== REPORT RESULT ==========")

        for row in result:
            print("-----------------------------------")

            if isinstance(row, dict):
                for key, value in row.items():
                    print(f"{key}: {value}")
            else:
                print(row)

        print("===================================")

    # ================= RUN APPLICATION =================

    def run(self):
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    self.customer_menu()
                elif choice == "2":
                    self.flight_menu()
                elif choice == "3":
                    self.hotel_menu()
                elif choice == "4":
                    self.tour_menu()
                elif choice == "5":
                    self.booking_menu()
                elif choice == "6":
                    self.payment_menu()
                elif choice == "7":
                    self.reports_menu()
                elif choice == "8":
                    print("Thank you for using TravelMate!")
                    break
                else:
                    print("Invalid choice. Please try again.")

            except Exception as error:
                print(f"Error: {error}")


if __name__ == "__main__":
    app = TravelMateApp()
    app.run()
