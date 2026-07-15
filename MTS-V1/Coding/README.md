# TerminalBox Cinema 🎬

A robust, pure Python Command-Line Interface (CLI) application for booking movie tickets. This project demonstrates backend engineering principles by utilizing a fully modular architecture with separated concerns for routing, business logic, file-based database management, and UI output generation.

## 🚀 Features

*   **Modular Architecture:** Clean separation between the Presentation Layer (`main.py`), Business Logic Layer (`movies.py`), and Output Layer (`ticket_printer.py`).
*   **File-Based Database:** Persistent storage using a structured `.txt` file that dynamically tracks movie availability, pricing, and live seat counts.
*   **Fault-Tolerant Routing:** Infinite `while` loops and robust `try-except` blocks ensure the application never crashes from invalid user inputs.
*   **Automated Ticket Printing:** Dynamically generates formatted, single-spaced physical `.txt` receipts saved to a dedicated local directory.

## 📁 Project Structure

```text
TerminalBox_Cinema/        # MTS: Movie Ticketing System/Coding
│── main.py                # The entry point and UI routing loop
│── movies.py              # Business logic, math, and database I/O
│── ticket_printer.py      # Output layer for formatting text files
└── Coding/
    │── movies.txt         # The local database
    └── Tickets/           # Directory where physical tickets are saved
🛠️ Setup & Installation
1. Clone the repository or download the files
Ensure main.py, movies.py, and ticket_printer.py are all in the same root directory.

2. Configure the local database
Create a folder named Coding in the root directory. Inside it, create a file named movies.txt and populate it with your initial movie data using the format MovieName,Price,TotalSeats:

Plaintext
Inception,250,50
Avatar,300,100
Interstellar,200,10
3. Set up the output directory
Inside the Coding folder, create an empty folder named Tickets. This is where the system will save the generated user receipts.

💻 Usage
Run the main application file from your terminal:

Bash
python main.py
(Note: Use python3 if you are on Linux or macOS).

Follow the on-screen prompts to enter your name, select a movie from the dynamically loaded database, and request your seats. If the transaction is successful, the database will automatically update, and your receipt will be printed to the Coding/Tickets/ folder.

👨‍💻 Author
Aadi Jain


***
