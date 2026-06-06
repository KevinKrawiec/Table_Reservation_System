# 🍽️ Table Reservation System

A lightweight, console-based restaurant table reservation system written in Python. This program allows you to manage restaurant rooms, check available tables, make reservations, and cancel them—all through a simple interactive command-line interface (CLI).

---

## ✨ Features

* **Room Management:** Add new rooms with a specific number of seats, or remove existing rooms.
* **Availability Checker:** Instantly display all available tables in a selected room.
* **Reservation Handling:** Book tables under a guest's name and easily cancel existing reservations.
* **Interactive Menu:** A simple CLI that keeps the program running and ready for your commands.

---

## 🚀 How to run

**Prerequisites:** You need Python 3.x installed on your computer.

1. Clone this repository or download the `table_reservation_system.py` file.
2. Open your terminal or command prompt.
3. Navigate to the folder containing the file and run:

    ```bash
    python table_reservation_system.py
    ```

---

## 🎮 Usage Guide

Upon launching, you will be prompted to name your restaurant. Then, you can choose from the following options:

| Option | Action | Description |
| :--- | :--- | :--- |
| **1** | **Check available tables** | Lists all unoccupied tables for a specific room. |
| **2** | **Reserve a table** | Assigns a guest's name to a specific table. |
| **3** | **Cancel a reservation** | Frees up a table by removing the guest's name. |
| **4** | **Add a new room** | *(Special Setting)* Creates a new room with *N* tables. |
| **5** | **Remove a room** | *(Special Setting)* Deletes a room entirely. |

---

## 🚧 Project Status & Roadmap

**Work in progress.** This is an early version of the project. It is fully functional, but I plan to keep developing and improving it over time. 

**Future planned improvements:**
- [ ] Add a clean "Exit" option to gracefully close the application from the main menu.
- [ ] Implement input validation (e.g., error handling to prevent crashes when non-numeric input is provided).
- [ ] Persist reservations to an external file (so data isn't lost after closing the program).
- [ ] Refactor and simplify the internal data structure for rooms.

*Feedback and suggestions are always welcome!*
