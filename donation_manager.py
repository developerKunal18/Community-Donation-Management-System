from datetime import date

from storage import load_donations, save_donations
from validators import (
    validate_text,
    validate_date,
    validate_amount,
    validate_phone,
    validate_donation_type,
    validate_status,
)


class DonationManager:

    def __init__(self):
        self.donations = load_donations()

    def _next_id(self):
        return max(
            (donation.get("id", 0) for donation in self.donations),
            default=0
        ) + 1

    def add_donation(
        self,
        donor_name,
        phone,
        donation_type,
        description,
        donation_date,
        amount=None
    ):
        donor_name = validate_text(donor_name, "Donor name")
        phone = validate_phone(phone)
        donation_type = validate_donation_type(donation_type)
        description = validate_text(description, "Description")
        donation_date = validate_date(donation_date)

        if donation_date > date.today().isoformat():
            raise ValueError("Donation date cannot be in the future.")

        if donation_type == "cash":
            if amount is None:
                raise ValueError("Cash donation requires an amount.")

            amount = validate_amount(amount)

        else:
            amount = None

        donation = {
            "id": self._next_id(),
            "donor_name": donor_name,
            "phone": phone,
            "donation_type": donation_type,
            "description": description,
            "amount": amount,
            "donation_date": donation_date,
            "status": "Received"
        }

        self.donations.append(donation)
        save_donations(self.donations)

        return donation

    def get_all_donations(self):
        return sorted(
            self.donations,
            key=lambda donation: donation.get("id", 0)
        )

    def search_donations(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            donation
            for donation in self.donations
            if keyword in donation.get("donor_name", "").lower()
            or keyword in donation.get("donation_type", "").lower()
            or keyword in donation.get("description", "").lower()
        ]

    def update_status(self, donation_id, new_status):
        new_status = validate_status(new_status)

        for donation in self.donations:
            if donation.get("id") == donation_id:
                donation["status"] = new_status
                save_donations(self.donations)
                return donation

        return None

    def get_donation(self, donation_id):
        for donation in self.donations:
            if donation.get("id") == donation_id:
                return donation

        return None

    def get_report(self):
        cash_total = sum(
            donation.get("amount") or 0
            for donation in self.donations
            if donation.get("donation_type") == "cash"
        )

        cash_count = sum(
            1 for donation in self.donations
            if donation.get("donation_type") == "cash"
        )

        item_count = sum(
            1 for donation in self.donations
            if donation.get("donation_type") == "item"
        )

        status_counts = {
            "Received": 0,
            "Distributed": 0,
            "Pending": 0
        }

        for donation in self.donations:
            status = donation.get("status", "Received")

            if status in status_counts:
                status_counts[status] += 1

        return {
            "total_donations": len(self.donations),
            "cash_count": cash_count,
            "item_count": item_count,
            "cash_total": round(cash_total, 2),
            "status_counts": status_counts
        }
