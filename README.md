# Community Donation Management System

A Python command-line application for managing community donations.
It supports cash donations, item donations, donor details, donation
status updates, searching, and reports.

## Features

- Add cash and item donations.
- Store donor names and phone numbers.
- Record donation dates and descriptions.
- Update donation status.
- Search donations by donor, type, or description.
- Generate donation reports.
- Calculate total cash donations.
- Store records using JSON.
- Validate user input.

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling
- Exception Handling

## Project Structure

Community_Donation_Manager/
│
├── main.py
├── donation_manager.py
├── storage.py
├── validators.py
├── data/
│   └── donations.json
├── requirements.txt
├── .gitignore
└── README.md

## Installation

1. Install Python 3.10 or above.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run the application:

   python main.py

No external Python packages are required.

## How to Use

1. Select Add Donation.
2. Enter donor details.
3. Choose cash or item donation.
4. Enter the description and donation date.
5. View all donation records.
6. Search donations when required.
7. Update the status when a donation is distributed.
8. Generate a donation report.

## Donation Status

- Received: Donation has been recorded.
- Distributed: Donation has been distributed.
- Pending: Donation is awaiting distribution.

## Example

Donor Name: Rahul Sharma
Phone Number: 9876543210
Donation Type: cash
Description: Community Food Fund
Donation Date: 2026-12-05
Cash Amount: 2500

Example report:

Total Donations : 1
Cash Donations  : 1
Item Donations  : 0
Cash Total      : Rs. 2500.00

## Data Storage

Donation records are stored in:

data/donations.json

The application creates this file automatically when records
are saved for the first time.

## Future Improvements

- Add a graphical user interface using Tkinter.
- Add donor-wise donation history.
- Export reports to Excel and PDF.
- Add monthly donation reports.
- Add administrator login.
- Add donation receipt generation.

## Author

Python Developer

## License

This project is created for educational and learning purposes.# Community Donation Management System

A Python command-line application for managing community donations.
It supports cash donations, item donations, donor details, donation
status updates, searching, and reports.

## Features

- Add cash and item donations.
- Store donor names and phone numbers.
- Record donation dates and descriptions.
- Update donation status.
- Search donations by donor, type, or description.
- Generate donation reports.
- Calculate total cash donations.
- Store records using JSON.
- Validate user input.

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling
- Exception Handling

## Project Structure

Community_Donation_Manager/
│
├── main.py
├── donation_manager.py
├── storage.py
├── validators.py
├── data/
│   └── donations.json
├── requirements.txt
├── .gitignore
└── README.md

## Installation

1. Install Python 3.10 or above.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run the application:

   python main.py

No external Python packages are required.

## How to Use

1. Select Add Donation.
2. Enter donor details.
3. Choose cash or item donation.
4. Enter the description and donation date.
5. View all donation records.
6. Search donations when required.
7. Update the status when a donation is distributed.
8. Generate a donation report.

## Donation Status

- Received: Donation has been recorded.
- Distributed: Donation has been distributed.
- Pending: Donation is awaiting distribution.

## Example

Donor Name: Rahul Sharma
Phone Number: 9876543210
Donation Type: cash
Description: Community Food Fund
Donation Date: 2026-12-05
Cash Amount: 2500

Example report:

Total Donations : 1
Cash Donations  : 1
Item Donations  : 0
Cash Total      : Rs. 2500.00

## Data Storage

Donation records are stored in:

data/donations.json

The application creates this file automatically when records
are saved for the first time.

## Future Improvements

- Add a graphical user interface using Tkinter.
- Add donor-wise donation history.
- Export reports to Excel and PDF.
- Add monthly donation reports.
- Add administrator login.
- Add donation receipt generation.

## Author

Python Developer

## License

This project is created for educational and learning purposes.
