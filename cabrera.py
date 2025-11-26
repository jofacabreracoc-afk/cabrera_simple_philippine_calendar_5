# ==========================================
# 📅 SIMPLE PHILIPPINES CALENDAR SYSTEM
# ==========================================

import os  # for clearing screen
import time  # for delays
import datetime  # for getting current date and time
import calendar  # >>> ADDED: For generating year calendars <<<

# ---------------------------------------------
# OFFICIAL PHILIPPINE HOLIDAYS
# ---------------------------------------------
christian_holidays = {  # dictionary storing official Christian holidays
    "01-01": "New Year's Day",
    "02-25": "People Power Revolution Anniversary",
    "04-09": "Araw ng Kagitingan",
    "05-01": "Labor Day",
    "06-12": "Independence Day",
    "08-21": "Ninoy Aquino Day",
    "08-26": "National Heroes Day",
    "11-01": "All Saints' Day",
    "11-02": "All Souls' Day",
    "11-30": "Bonifacio Day",
    "12-08": "Feast of the Immaculate Conception",
    "12-24": "Christmas Eve",
    "12-25": "Christmas Day",
    "12-30": "Rizal Day",
    "12-31": "New Year's Eve"
}

muslim_holidays = {  # dictionary storing official Muslim holidays (no fixed dates)
    "Eid'l Fitr": "Islamic celebration of breaking the fast",
    "Eid'l Adha": "Islamic Festival of Sacrifice"
}

# ---------------------------------------------
# CUSTOM EVENTS DICTIONARY
# ---------------------------------------------
custom_events = {}  # dictionary to store user-added events

# ---------------------------------------------
# SMALL FUNCTIONS
# ---------------------------------------------
def clear():  # clears terminal screen
    os.system("cls" if os.name == "nt" else "clear")

# ---------------------------------------------
# LIVE CLOCK
# ---------------------------------------------
def live_clock():  # shows live updating date and time
    while True:
        clear()  # clear terminal
        now = datetime.datetime.now()  # get current time
        print("=" * 45)
        print(" PHILIPPINES CALENDAR SYSTEM ".center(45, "="))
        print("=" * 45)
        print("📅 Date:", now.strftime("%A, %B %d, %Y"))  # display date
        print("⏰ Time:", now.strftime("%I:%M:%S %p"))  # display time
        print("-" * 45)
        print("Press ENTER to open the menu...")
        time.sleep(1)  # refresh every second
        try:
            if os.name == "nt":  # Windows
                import msvcrt
                if msvcrt.kbhit() and msvcrt.getch() == b'\r':  # check if Enter pressed
                    break
            else:  # Mac/Linux
                import select, sys
                i, _, _ = select.select([sys.stdin], [], [], 0)
                if i:  # Enter pressed
                    sys.stdin.readline()
                    break
        except:
            break  # break on any error

# ---------------------------------------------
# SHOW HOLIDAYS
# ---------------------------------------------
def show_holidays(holidays):  # show Christian holidays
    clear()
    for date, name in holidays.items():  # loop through dictionary
        print(f"{date} → {name}")
    input("\nPress Enter to return to menu...")  # wait for user

def show_muslim_holidays():  # show Muslim holidays
    clear()
    for name, desc in muslim_holidays.items():  # loop through dictionary
        print(f"{name} → {desc}")
    input("\nPress Enter to return to menu...")  # wait for user

# ---------------------------------------------
# ADD CUSTOM EVENT
# ---------------------------------------------
def add_event():  # allow user to add custom events
    while True:
        clear()
        date_str = input("Enter date (YYYY-MM-DD, or Enter to stop): ").strip()
        if not date_str:  # stop if Enter
            break
        name = input("Enter event name: ").strip()
        if not name:  # error if empty
            print("⚠️ Invalid input.")
            time.sleep(1)
            continue
        custom_events.setdefault(date_str, []).append(name)  # add to dictionary
        print("✅ Event added!")
        time.sleep(1)

# ---------------------------------------------
# SHOW CUSTOM EVENTS
# ---------------------------------------------
def show_custom():  # display all user-added events
    clear()
    if not custom_events:
        print("No custom events found.")
    else:
        for date, events in sorted(custom_events.items()):  # sort by date
            print(date, "→", ", ".join(events))  # join multiple events
    input("\nPress Enter to return to menu...")

# ---------------------------------------------
# REMOVE CUSTOM EVENT
# ---------------------------------------------
def remove_event():  # remove one or multiple custom events
    while True:
        clear()
        if not custom_events:
            print("No custom events to remove.")
            input("\nPress Enter to return to menu...")
            break
        print("⭐ YOUR CUSTOM EVENTS:\n")
        all_events = []  # list to keep track of all events
        for date, events in sorted(custom_events.items()):
            for e in events:
                all_events.append((date, e))  # add tuples
        for idx, (date, e) in enumerate(all_events, start=1):  # show numbered list
            print(f"{idx}. {date} → {e}")

        choice = input("\nEnter number(s) of event(s) to remove separated by commas (or Enter to stop): ").strip()
        if not choice:  # stop if Enter
            break
        selections = [x.strip() for x in choice.split(",")]  # handle multiple numbers
        invalid = False
        for sel in selections:  # check validity
            if not sel.isdigit() or int(sel) < 1 or int(sel) > len(all_events):
                invalid = True
                break
        if invalid:
            print("⚠️ Invalid choice(s). Try again.")
            time.sleep(1)
            continue
        for sel in sorted([int(x) for x in selections], reverse=True):  # remove in reverse order
            date, event_name = all_events[sel - 1]
            custom_events[date].remove(event_name)
            if not custom_events[date]:  # delete empty date
                del custom_events[date]
            print(f"✅ Event '{event_name}' removed!")
        time.sleep(1)

# ---------------------------------------------
# >>> FINAL: YEARLY CALENDAR (4 MONTHS HORIZONTAL, CLEAN SPACING) <<<
# ---------------------------------------------
def show_year_calendar():
    clear()
    while True:
        year_input = input("Enter year (e.g., 2025) or press Enter to go back: ").strip()
        if not year_input:
            return  # go back to menu
        if not year_input.isdigit() or int(year_input) < 1:
            print("⚠️ Invalid year. Try again.")
            time.sleep(1)
            clear()
            continue

        year = int(year_input)
        clear()
        print(f"📅 CALENDAR FOR YEAR {year}\n")

        cal = calendar.TextCalendar()
        # 4 months per row, width=2, lines=1, spacing=10
        year_text = cal.formatyear(year, 2, 1, 10, 4)

        print(year_text)
        input("\nPress Enter to return to menu...")
        break

# ---------------------------------------------
# MAIN MENU
# ---------------------------------------------
def main():  # main menu loop
    while True:
        live_clock()  # show live clock first
        clear()
        now = datetime.datetime.now()  # get current time
        print("=" * 45)
        print(" PHILIPPINES CALENDAR SYSTEM ".center(45, "="))
        print("=" * 45)
        print("📅 Date:", now.strftime("%A, %B %d, %Y"))
        print("⏰ Time:", now.strftime("%I:%M:%S %p"))
        print("-" * 45)
        print("1️⃣  Show Christian Holidays")
        print("2️⃣  Show Muslim Holidays")
        print("3️⃣  Add Custom Event")
        print("4️⃣  Show Custom Events")
        print("5️⃣  Remove Custom Event")
        print("6️⃣  View Yearly Calendar")  # >>> ADDED MENU OPTION <<<
        print("7️⃣  Exit")

        choice = input("\nEnter your choice (1–7): ").strip()  # user input

        if choice == "1":
            show_holidays(christian_holidays)
        elif choice == "2":
            show_muslim_holidays()
        elif choice == "3":
            add_event()
        elif choice == "4":
            show_custom()
        elif choice == "5":
            remove_event()
        elif choice == "6":  # >>> ADDED OPTION HANDLER <<<
            show_year_calendar()
        elif choice == "7":  # exit program
            print("\n👋 Goodbye! Have a nice day.")
            break
        else:
            print("⚠️ Invalid choice.")
            time.sleep(1)

# ---------------------------------------------
# START PROGRAM
# ---------------------------------------------
if __name__ == "__main__":
    main()  # start main menu