import logging
def show_menu():
    print("\n===== SMART ENERGY MONITOR =====")
    print("1. View Devices")
    print("2. Update Energy Indices")
    print("3. Activate Overload Alert")
    print("4. Calculate Energy Cost")
    print("5. Exit")

def show_devices(devices):
    if len(devices) == 0:
        print("System has no devices.")
        return

    print(
        f"{'ID':<8}{'LOCATION':<25}"
        f"{'OLD INDEX':<15}{'NEW INDEX':<15}{'STATUS':<15}"
    )

    for device in devices:
        print(
            f"{device['id']:<8}"
            f"{device['location']:<25}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )

def input_non_negative_number(message):
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Value must be >= 0.")
                continue

            return value

        except ValueError:
            print("Invalid number. Please try again.")


def find_device_by_id(devices, device_id):
    for device in devices:
        if device["id"] == device_id:
            return device
    return None

def update_indices(devices):
    device_id = input("Enter device ID: ").strip()
    device = find_device_by_id(devices, device_id)
    if device is None:
        print("ERR-E01: Device not found.")
        return
    old_index = input_non_negative_number("Enter old index: ")
    while True:
        new_index = input_non_negative_number("Enter new index: ")

        if new_index < old_index:
            print("ERR-E02: New index must be >= old index.")
            continue
        break
    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info("Updated indices for device %s", device_id)

    print("Update successful.")


def activate_overload_alert(devices):
    device_id = input("Enter device ID: ").strip()
    device = find_device_by_id(devices, device_id)
    if device is None:
        print("ERR-E01: Device not found.")
        return
    if device["status"] == "Overload":
        print("ERR-E04: Device already in overload status.")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"
        logging.warning("Overload alert activated for device %s",device_id)
        print("Overload alert activated successfully.")
    else:
        print("Consumption does not exceed overload threshold.")


def calculate_energy_financials(devices):
    total_consumption = 0

    for device in devices:
        total_consumption += (device["new_index"] - device["old_index"])
    unit_price = 3000
    total_cost = total_consumption * unit_price
    discount_percent = 0
    if total_consumption >= 50000:
        discount_percent = 3
    final_cost = total_cost * (1 - discount_percent / 100)
    return (total_consumption,discount_percent,final_cost)


def display_financial_report(devices):
    total_consumption, discount_percent, final_cost = (
        calculate_energy_financials(devices)
    )

    print("\n===== ENERGY REPORT =====")
    print(f"Total Consumption : {total_consumption:,} kWh")
    print(f"Discount Applied  : {discount_percent}%")
    print(f"Final Cost        : {final_cost:,.0f} VND")


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        },
        {
            "id": "M03",
            "location": "Packing Area",
            "old_index": 1000,
            "new_index": 12000,
            "status": "Normal"
        }
    ]

    while True:
        show_menu()

        try:
            choice = int(input("Choose: "))
            if choice == 1:
                show_devices(devices)
            elif choice == 2:
                update_indices(devices)
            elif choice == 3:
                activate_overload_alert(devices)
            elif choice == 4:
                display_financial_report(devices)
            elif choice == 5:
                print("Thank you for using Smart Energy Monitor.")
                break
            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()