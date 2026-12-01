# OOFPP-Habits-Project
Habit Tracking Application – DLBDSOOFPP01
# HABIT TRACKING APPLICATION

### Object-Oriented and Functional Programming with Python

![Python](https://img.shields.io/badge/Python-3.7+-3776AB)
![Storage](https://img.shields.io/badge/Storage-JSON-lightgrey)
![Interface](https://img.shields.io/badge/Interface-CLI-lightgrey)
![Version](https://img.shields.io/badge/Version-1.0-black)

---

## DOCUMENT CONTROL

| DOCUMENT INFORMATION | DETAILS |
|---|---|
| Document ID | HTA-README-001 |
| Project | Habit Tracking Application |
| Document Type | Technical Documentation |
| Institution | IU International University of Applied Sciences |
| Module Code | DLBDSOOFPP01 |
| Author | Soumeya Smahi |
| Version | 1.0 |
| Issue Date | December 2026 |
| Classification | Academic Portfolio Submission |

---

## 01. PROJECT OVERVIEW

### Executive Summary

The Habit Tracking Application is a Python-based software 
solution designed for managing recurring habits and 
evaluating behavioral consistency over time.

The system maintains structured records of daily, weekly 
and monthly habits, their completion history and resulting 
streak performance.

The application integrates object-oriented programming, 
functional programming and persistent data storage within 
a modular command-line environment.

### Project Objective

Developing a structured and maintainable application that 
demonstrates the practical application of object-oriented 
and functional programming while fulfilling the specified 
habit management and analytical requirements.

---

## 02. TECHNICAL SPECIFICATIONS

| COMPONENT | SPECIFICATION |
|---|---|
| Programming Language | Python 3.7+ |
| Programming Paradigms | OOP and Functional Programming |
| User Interface | Command-Line Interface (CLI) |
| Data Persistence | JSON |
| Testing Framework | unittest |
| Version Control | Git / GitHub |
| External Dependencies | None |

---

## 03. SYSTEM ARCHITECTURE

The application follows a modular architecture, separating 
habit representation, operational logic, analytical 
functionality, data persistence and user interaction.

### Repository Structure

    OOFPP-Habits-Project/
    |
    |-- main.py
    |-- habit.py
    |-- operations.py
    |-- analytics.py
    |-- storage.py
    |-- habit_tracker_data.json
    |-- test_habits.py
    |-- README.md

### Component Responsibilities

| MODULE | RESPONSIBILITY |
|---|---|
| main.py | Application execution and user interaction |
| habit.py | Object-oriented habit representation |
| operations.py | Habit management and operational logic |
| analytics.py | Streak calculation and analysis |
| storage.py | Data serialization and persistence |
| habit_tracker_data.json | Structured habit records |
| test_habits.py | Functional verification through unit testing |
| README.md | Technical and operational documentation |

### System Interaction

```mermaid
flowchart TD
    A[User] --> B[Command-Line Interface]
    B --> C[Habit Operations]
    B --> D[Analytics]
    C --> E[Habit Objects]
    D --> E
    C --> F[Storage Module]
    B --> F
    F --> G[(JSON Data)]
    F --> E
```

---

## 04. CORE SYSTEM CAPABILITIES

| ID | FUNCTIONAL CAPABILITY |
|---|---|
| FR-01 | Habit creation |
| FR-02 | Habit deletion |
| FR-03 | Daily, weekly and monthly periodicity |
| FR-04 | Habit completion recording |
| FR-05 | Creation and completion timestamps |
| FR-06 | Habit filtering by periodicity |
| FR-07 | Current streak calculation |
| FR-08 | Longest streak calculation |
| FR-09 | Persistent data storage |
| FR-10 | Predefined habit initialization |

---

## 05. PREDEFINED HABIT EXAMPLES

The application incorporates fifteen predefined habits 
distributed across three periodicity categories, in 
accordance with the initial project conception.

| DAILY | WEEKLY | MONTHLY |
|---|---|---|
| Drink water | Deep clean house | Visit an elderly care home |
| Walk 40 mins | Write to a pen pal | Finish one book |
| Study Deutsch 1h | Visit a new cafe | Go to SPA |
| Rank in game 90 mins | Do one charity activity | Review monthly expenses |
| Journal | Try a new recipe | Bake a cake |

### Example Tracking Data

The predefined dataset contains four weeks of simulated 
completion records covering November 2–29, 2026.

Completed and missed periods are incorporated to support 
the evaluation of consecutive and interrupted streaks.

---

## 06. DATA MODEL AND PERSISTENCE

Each habit is represented as an object containing the 
following attributes:

| ATTRIBUTE | DATA TYPE | DESCRIPTION |
|---|---|---|
| task | String | Habit designation |
| periodicity | String | Recurrence category |
| created_at | String | Creation timestamp |
| completion_dates | List | Recorded completion timestamps |

### Data Representation

```json
{
    "task": "Drink water",
    "periodicity": "Daily",
    "created_at": "2026-11-02T08:00:00",
    "completion_dates": [
        "2026-11-02T18:00:00",
        "2026-11-03T18:00:00"
    ]
}
```

Habit records are serialized into JSON format to maintain 
data continuity between independent application sessions.

---

## 07. ANALYTICAL FUNCTIONALITY

The analytical component evaluates habit completion 
records according to their respective periodicities.

| ANALYTICAL OPERATION | DESCRIPTION |
|---|---|
| Habit Listing | Retrieval of registered habits |
| Periodicity Filtering | Retrieval by recurrence category |
| Current Streak | Evaluation of ongoing consistency |
| Longest Streak | Maximum consecutive completion periods |
| Overall Longest Streak | Identification of the highest recorded streak |

Completion records are grouped into their corresponding 
periods to prevent multiple completions within the same 
period from artificially increasing streak values.

---

## 08. INSTALLATION AND EXECUTION

### System Requirements

- Python version 3.7 or later.
- Windows, macOS or Linux.
- No external Python packages required.

### Installation Procedure

1. Access the GitHub repository.
2. Select Code > Download ZIP.
3. Extract the repository contents.
4. Open the extracted project directory.
5. Open a terminal within the project directory.

### Application Execution

Windows:

```bash
python main.py
```

macOS / Linux:

```bash
python3 main.py
```

---

## 09. APPLICATION OPERATION

### Main Menu

```text
===== HABIT TRACKER =====

1. Habits
2. Check Off
3. Analytics
4. Settings
5. Exit
```

### Operational Procedures

| OPERATION | PROCEDURE |
|---|---|
| Create Habit | Habits > Periodicity > Add Habit |
| Delete Habit | Habits > Periodicity > Delete Habit |
| List Habits | Habits > Periodicity > List Habits |
| Complete Habit | Check Off > Periodicity > Habit Name |
| Analyse Progress | Analytics > Select Analytical Operation |
| Save Progress | Settings > Save Progress |
| Exit Application | Main Menu > Exit |

Data is automatically saved following habit creation, 
deletion, completion and normal application termination.

---

## 10. TESTING AND VALIDATION

The application includes a unit testing suite designed 
to evaluate the reliability of its core components.

### Testing Scope

| TEST CATEGORY | VALIDATION OBJECTIVE |
|---|---|
| Habit Representation | Object initialization |
| Habit Completion | Completion history recording |
| Habit Retrieval | Listing, filtering and searching |
| Daily Analytics | Daily streak calculations |
| Weekly Analytics | Weekly streak calculations |
| Monthly Analytics | Monthly streak calculations |
| Interrupted Streaks | Detection of missed periods |
| Data Persistence | JSON storage and retrieval |

### Test Execution

Windows:

```bash
python -m unittest test_habits -v
```

macOS / Linux:

```bash
python3 -m unittest test_habits -v
```

Storage testing is performed within a temporary directory 
to preserve the original application dataset.

---

## 11. PROJECT LIFECYCLE

| PHASE | DESIGNATION | SCOPE |
|---|---|---|
| Phase 1 | Conception | Requirements analysis and technical conception |
| Phase 2 | Development | Implementation and component integration |
| Phase 3 | Finalization | Testing, documentation and final delivery |

---

## 12. PROJECT REPOSITORY

**GitHub Repository**

https://github.com/soumeya-lvl-99/OOFPP-Habits-Project

---
## 13. PROJECT PORTFOLIO DOCUMENTATION

The following documentation constitutes the complete technical and academic record of the project lifecycle.

| PHASE | DOCUMENT TITLE | ACCESS |
|---|---|---|
| 01 | Technical Conception | [View PDF](Soumeya-Smahi_9210980_OOFPP_Habits_Submission_Conception.pdf) |
| 02 | Software Development | [View PDF](Smahi-Soumeya_9210980_OOFPP_Habits_Submission_Developement.pdf) |
| 03 | Project Finalization | [View PDF](Smahi-Soumeya_9210980_OOFPP_Habits_Submission_Finalization.pdf-2.pdf) |

---



_______________________________________________

IU International University of Applied Sciences

Academic Portfolio Submission — December 2026

**END OF DOCUMENT**
