# TravelMate – Travel Booking System

## 1. Project Overview

TravelMate is a console-based Travel Booking System developed using Python and Microsoft SQL Server.

The application helps users manage travel-related services, including flights, hotels, tour packages, customer information, bookings, and payments.

It provides a menu-driven interface that allows users to perform CRUD operations, create and cancel bookings, view travel itineraries, process payments, and generate reports.

The project follows a modular architecture using entities, DAO service implementations, custom exceptions, database utilities, and unit testing.

## 2. Objectives

- Manage customer information.
- Manage flight, hotel, and tour details.
- Check and update available inventory.
- Create and cancel travel bookings.
- Retrieve booking information and itineraries.
- Process and verify payments.
- Generate business reports.
- Handle application errors using custom exceptions.
- Maintain database connectivity using Python and SQL Server.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Microsoft SQL Server | Database management |
| SQL Server Express | Database server |
| pyodbc | Python-SQL Server connectivity |
| ODBC Driver 18 | Database connection |
| unittest | Unit testing |
| VS Code | Development environment |
| Git and GitHub | Version control |

## 4. Project Structure

```text
TravelMate/
│
├── dao/
│   ├── __init__.py
│   ├── i_customer_service.py
│   ├── i_flight_service.py
│   ├── i_hotel_service.py
│   ├── i_tour_service.py
│   ├── i_booking_service.py
│   ├── i_payment_service.py
│   ├── customer_service.py
│   ├── flight_service.py
│   ├── hotel_service.py
│   ├── tour_service.py
│   ├── booking_service.py
│   ├── payment_service.py
│   └── report_service.py
│
├── entity/
│   ├── __init__.py
│   ├── bookable.py
│   ├── flight.py
│   ├── hotel.py
│   ├── tour.py
│   ├── customer.py
│   ├── booking.py
│   ├── package_booking.py
│   └── payment.py
│
├── exception/
│   ├── __init__.py
│   ├── inventory_unavailable_error.py
│   ├── invalid_booking_date_error.py
│   ├── booking_cancellation_error.py
│   ├── refund_calculation_error.py
│   ├── passport_validation_error.py
│   ├── booking_not_found_error.py
│   └── payment_mismatch_error.py
│
├── util/
│   ├── __init__.py
│   ├── config.ini
│   ├── property_util.py
│   └── db_connection.py
│
├── main/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   ├── test_connection.py
│   ├── test_entities.py
│   ├── test_exceptions.py
│   ├── test_dao_interfaces.py
│   ├── test_customer_service.py
│   ├── test_customer_crud.py
│   ├── test_flight_service.py
│   ├── test_flight_crud.py
│   ├── test_hotel_service.py
│   ├── test_hotel_crud.py
│   ├── test_tour_service.py
│   ├── test_tour_crud.py
│   ├── test_booking_service.py
│   ├── test_payment_service.py
│   └── test_report_service.py
│
└── README.md
```

## 5. Application Modules

### Customer Management
- Add new customers.
- View customer details.
- View all customers.
- Update customer information.
- Delete customer records.

### Flight Management
- Add flight details.
- View available flights.
- Search flights using Flight ID.
- Update flight information.
- Delete flight records.
- Manage available seats.

### Hotel Management
- Add hotel details.
- View hotel information.
- Search hotels using Hotel ID.
- Update hotel information.
- Delete hotel records.
- Manage available rooms.

### Tour Management
- Add tour details.
- View available tours.
- Search tours using Tour ID.
- Update tour information.
- Delete tour records.
- Manage available tour slots.

### Booking Management
- Create a booking.
- View booking details using Booking ID.
- View bookings by customer.
- Cancel a booking.
- Restore inventory when a booking is cancelled.
- View the itinerary associated with a booking.

### Payment Management
- Process payments.
- View payment details using Payment ID.
- View payments associated with a booking.
- Verify payment amounts against booking amounts.
- Prevent duplicate payments for the same booking.

**Note:** Payment processing is simulated within the application. It does not connect to an actual bank, UPI provider, or payment gateway. The current database schema does not persist payment status separately.

### Reports

The application provides the following reports:

1. Most Popular Destinations
2. Upcoming Itinerary by Customer
3. Monthly Booking Revenue
4. Low Inventory Alerts
5. Cancellation Rate by Booking Type
6. Top Spending Customers

## 6. Database Design

Database Name: `TravelMateDB`

The application uses six SQL Server tables.

| Table Name | Description |
|---|---|
| Customer | Stores customer information |
| Flight | Stores flight and seat availability details |
| Hotel | Stores hotel and room availability details |
| Tour | Stores tour and slot availability details |
| Booking | Stores booking information |
| Payment | Stores payment information |

### Database Relationships

- A customer can have multiple bookings.
- Each booking belongs to a customer.
- A booking references a flight, hotel, or tour through its BookingType and ReferenceID.
- A booking can have associated payment records.

**Database design note:** The current Booking table contains one BookingType and one ReferenceID per booking. Therefore, the implemented database booking flow supports one referenced travel component per booking. A multi-component package booking requires additional database design support.

## 7. Database Configuration

The database connection settings are maintained in:

`util/config.ini`

Example configuration:

```ini
[database]
server = .\SQLEXPRESS
database = TravelMateDB
driver = ODBC Driver 18 for SQL Server
username =
password =
trusted_connection = yes
trust_server_certificate = yes
port =
```

Update these settings according to your SQL Server installation.

The application uses `PropertyUtil` to read the configuration and `DBConnection` to establish and manage database connections.

## 8. Prerequisites

Before running the application, install or configure:

- Python 3.12
- Microsoft SQL Server Express
- SQL Server Management Studio (SSMS)
- Microsoft ODBC Driver 18 for SQL Server
- Visual Studio Code
- Python package `pyodbc`

## 9. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project

```bash
cd TravelMate
```

### Step 3: Create a Virtual Environment

```bash
py -3.12 -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install pyodbc
```

### Step 6: Create the Database

Open SQL Server Management Studio and connect to your SQL Server instance.

Create the database:

```sql
CREATE DATABASE TravelMateDB;
```

Execute the project database creation and sample-data insertion scripts in the database.

### Step 7: Configure Database Connection

Update `util/config.ini` with your SQL Server details.

### Step 8: Test Database Connectivity

From the project root directory, execute:

```powershell
py -3.12 -m unittest tests.test_connection -v
```

## 10. Running the Application

From the project root directory, execute:

```powershell
py -3.12 -m main.main
```

The application displays a menu-driven console interface.

Select the required option to access customer, flight, hotel, tour, booking, payment, or reporting operations.

## 11. Running Unit Tests

The project uses Python's built-in `unittest` framework.

### Run All Test Cases

Execute the following command from the project root:

```powershell
py -3.12 -m unittest discover -s tests -v
```

This command automatically discovers and executes all test files inside the `tests` directory.

### Run an Individual Test Module

Example:

```powershell
py -3.12 -m unittest tests.test_booking_service -v
```

```powershell
py -3.12 -m unittest tests.test_payment_service -v
```

### Expected Test Result

```text
----------------------------------------------------------------------
Ran XX tests in X.XXXs

OK
```

## 12. Exception Handling

The application defines custom exceptions to handle application-specific errors.

| Exception | Purpose |
|---|---|
| InventoryUnavailableError | Handles insufficient inventory |
| InvalidBookingDateError | Handles invalid booking dates |
| BookingCancellationError | Handles booking cancellation errors |
| RefundCalculationError | Handles refund calculation errors |
| PassportValidationError | Handles passport validation errors |
| BookingNotFoundError | Handles missing booking records |
| PaymentMismatchError | Handles payment amount mismatches |

These exceptions help provide meaningful error messages and improve application reliability.

## 13. Application Architecture

The application follows a modular, service-oriented structure.

**Entity Layer**

Contains Python classes representing customers, flights, hotels, tours, bookings, and payments.

**DAO Layer**

Contains abstract service interfaces and their concrete implementations. It handles database operations and business-related data retrieval.

**Exception Layer**

Contains custom exceptions for handling application errors.

**Utility Layer**

Manages database configuration, configuration file reading, and SQL Server connectivity.

**Main Layer**

Provides the console menu and connects user operations with the corresponding service implementations.

**Testing Layer**

Contains unit tests for entities, interfaces, database connectivity, CRUD operations, bookings, payments, and reports.


## 14. Conclusion

TravelMate demonstrates the development of a modular, database-driven travel booking application using Python and Microsoft SQL Server.

The project applies object-oriented programming, abstraction, inheritance, database connectivity, CRUD operations, exception handling, transaction management, and unit testing.

It provides a foundation for building more advanced travel management applications.

---

**Project:** TravelMate – Travel Booking System  
**Programming Language:** Python 3.12  
**Database:** Microsoft SQL Server  
**Testing Framework:** unittest  
**Application Type:** Console-Based Application