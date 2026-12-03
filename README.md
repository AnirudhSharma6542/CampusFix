
# CampusFix 🚀
### A Smart Campus Problem Reporter and Lost-and-Found Finder

CampusFix is a Python-based command-line application developed to make campus management easier by organizing campus issues and lost-and-found records in one place.

The project helps students report campus problems, prioritize urgent issues, register missing or found items, and find possible matches.

## ✨ Features

- **Issue Reporting:** Report campus problems with location, category, and description.
- **Priority Ranking:** Automatically rank issues based on urgency, safety risk, and waiting time.
- **Lost-and-Found Register:** Add and manage missing and found items.
- **Possible Match Finder:** Find potential matches between missing and found items.
- **Campus Summary:** View open issues categorized by location and category.
- **CSV Data Storage:** Save and retrieve records using CSV files.

## 🛠️ Technologies Used

- Python 3
- CSV Module
- OS Module
- Datetime Module

## 📊 Priority Calculation

CampusFix uses the following formula:

`Priority Score = (Urgency × 2) + (Safety Risk × 3) + Waiting-Time Bonus`

Waiting-Time Bonus:

`min(waiting days // 3, 5)`

Urgency and safety risk are rated from 1 to 5.

## ⚙️ How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Make sure Python 3 is installed.
4. Run the following command:

```bash
python campusfix.py
```

## 📁 Project Structure

```text
CampusFix/
│
├── campusfix.py
├── issues.csv
├── items.csv
└── README.md
```

*Note: CSV files are created or updated when records are saved.*

## 💡 How It Works

1. Start the CampusFix application.
2. Select an option from the main menu.
3. Enter the required issue or item details.
4. The program processes the information.
5. Records are saved in CSV files.
6. Previously saved records can be loaded in future sessions.

## 🔮 Future Improvements

- Graphical User Interface (GUI)
- Web-based application
- Photo attachments for lost-and-found items
- Duplicate issue detection
- Issue status tracking
- Notifications and verified item handover

## 🎓 Academic Project

**University:** Bennett University  
**Course:** Computational Thinking and Programming  
**Academic Year:** 2026–27  
**Project:** CampusFix – Milestone 2

---

**CampusFix – Making Campus Problem Reporting Smarter and Simpler.**
