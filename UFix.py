# UFix! - Car Maintenance Program
# Helping users determine when their next vehicle service is due.

import sqlite3

con = sqlite3.connect("UFix.db")
cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS Vehicles (
        ID INTEGER,
        YEAR INTEGER,
        MAKE TEXT,
        MODEL TEXT,
        MILEAGE INTEGER
    )
""")
# cur.execute("""
#     INSERT INTO Vehicles IF NOT EXISTS (user_id, year, make, model, mileage)
#     VALUES (?, ?, ?, ?, ?)
# """, (1, 2005, "GMC", "Denali", 253000))
con.commit()
con.close()
#sqlite_master

# *** SQL integration not fully supported, yet! ***

# Maintenance intervals in miles for GM models between 1990-2026 (More to come!)
maintenance_items = {
        "Engine Oil and Filter": 7500,
    "Tire Rotation": 7500,
    "General Vehicle Inspection": 7500,
    "Brake System Inspection": 7500,
    "Steering and Suspension Inspection": 7500,
    "Fluid Level Inspection": 7500,
    "Cabin Air Filter": 22500,
    "Engine Air Filter": 45000,
    "Transmission Fluid - Severe Use": 45000,
    "Transfer Case Fluid - Severe Use": 45000,
    "Fuel System Inspection": 45000,
    "Spark Plugs": 97500,
    "Ignition Wire Inspection": 97500,
    "Engine Coolant": 150000,
    "Accessory Drive Belt Inspection": 150000
}

# Ask user for vehicle information
def get_vehicle():

    print("\n===== Welcome to UFix! =====")

    year = input("\nEnter your vehicle year: ")
    make = input("Enter your vehicle make: ")
    model = input("Enter your vehicle model: ")

    while True:
        try:
            mileage = int(input("Enter your current mileage: "))

            if mileage >= 0:
                break
            else:
                print("Mileage cannot be negative.")

        except ValueError:
            print("Please enter mileage as a number.")

    return year, make, model, mileage


# Display the user's vehicle information
def show_vehicle(year, make, model, mileage):

    print("\nYour Vehicle:")
    print(f"Year: {year}")
    print(f"Make: {make}")
    print(f"Model: {model}")
    print(f"Current Mileage: {mileage:,}")

# Calculate the next service interval for each maintenance item (By far the trickiest block I had to write)
def check_maintenance(mileage):

    print("\n===== Upcoming Maintenance =====")
# seperate the service from the interval in my dictionary by using .items()
    for service, interval in maintenance_items.items():

        # Calculate the next interval after current mileage (rounding down)
        next_service = ((mileage // interval) + 1) * interval

        # Calculate mileage left by subtracting mileage from next service
        miles_left = next_service - mileage

        print(
            f"\n{service}: Due at {next_service:,} miles "
            f"({miles_left:,} miles remaining) " )
            

def main():

    year, make, model, mileage = get_vehicle()

    show_vehicle(year, make, model, mileage)

    check_maintenance(mileage)

    print("\n===== Thanks for using UFix! =====")

# Call functions created under main
main()