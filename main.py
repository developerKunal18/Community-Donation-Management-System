from datetime import date

from donation_manager import DonationManager


manager = DonationManager()


def display_donations(donations):
    if not donations:
        print("\nNo donation records found.")
        return

    print("\n" + "=" * 100)
    print(
        f"{'ID':<5}"
        f"{'Donor':<20}"
        f"{'Type':<12}"
        f"{'Description':<22}"
        f"{'Amount':<12}"
        f"{'Date':<14}"
        f"{'Status':<14}"
    )
    print("=" * 100)

    for donation in donations:
        amount = donation.get("amount")

        amount_text = (
            f"Rs. {amount:.2f}" if amount is not None else "-"
        )

        print(
            f"{donation['id']:<5}"
            f"{donation['donor_name'][:18]:<20}"
            f"{donation['donation_type']:<12}"
            f"{donation['description'][:20]:<22}"
            f"{amount_text:<12}"
            f"{donation['donation_date']:<14}"
            f"{donation['status']:<14}"
        )

    print("=" * 100)


def add_donation():
    print("\n--- Add New Donation ---")

    try:
        donor_name = input("Donor Name: ")
        phone = input("Phone Number: ")

        donation_type = input(
            "Donation Type (cash/item): "
        )

        description = input(
            "Description (e.g. School supplies, Food): "
        )

        donation_date = input(
            f"Donation Date (YYYY-MM-DD) "
            f"[default: {date.today()}]: "
        ).strip()

        if not donation_date:
            donation_date = date.today().isoformat()

        amount = None

        if donation_type.strip().lower() == "cash":
            amount = input("Cash Amount (Rs.): ")

        donation = manager.add_donation(
            donor_name,
            phone,
            donation_type,
            description,
            donation_date,
            amount
        )

        print("\nDonation added successfully!")
        print(f"Donation ID: {donation['id']}")

    except ValueError as error:
        print(f"\nError: {error}")


def view_donations():
    donations = manager.get_all_donations()
    display_donations(donations)


def search_donations():
    keyword = input(
        "\nEnter donor name, type, or description: "
    )

    results = manager.search_donations(keyword)
    display_donations(results)


def update_donation_status():
    print("\n--- Update Donation Status ---")

    try:
        donation_id = int(input("Enter Donation ID: "))

        if donation_id <= 0:
            print("ID must be greater than zero.")
            return

        donation = manager.get_donation(donation_id)

        if donation is None:
            print("Donation record not found.")
            return

        print(f"Current Status: {donation['status']}")

        new_status = input(
            "New Status (Received/Distributed/Pending): "
        )

        updated = manager.update_status(
            donation_id,
            new_status
        )

        if updated:
            print("Donation status updated successfully.")

    except ValueError as error:
        print(f"\nError: {error}")


def donation_report():
    report = manager.get_report()

    print("\n========== DONATION REPORT ==========")

    print(f"Total Donations : {report['total_donations']}")
    print(f"Cash Donations  : {report['cash_count']}")
    print(f"Item Donations  : {report['item_count']}")
    print(f"Cash Total      : Rs. {report['cash_total']:.2f}")

    print("\nDonation Status Summary:")

    for status, count in report["status_counts"].items():
        print(f"{status:<15}: {count}")

    print("=====================================")


def main():
    while True:
        print("\n================================")
        print(" COMMUNITY DONATION MANAGER")
        print("================================")
        print("1. Add Donation")
        print("2. View All Donations")
        print("3. Search Donations")
        print("4. Update Donation Status")
        print("5. Donation Report")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_donation()

        elif choice == "2":
            view_donations()

        elif choice == "3":
            search_donations()

        elif choice == "4":
            update_donation_status()

        elif choice == "5":
            donation_report()

        elif choice == "6":
            print("\nThank you for using Community Donation Manager!")
            break

        else:
            print("\nInvalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
