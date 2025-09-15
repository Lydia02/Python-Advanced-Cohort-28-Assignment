from datetime import datetime, timedelta

class DuplicateVisitorError(Exception):
    def _init_(self, name):
        self.message = f"{name} visitor already exists. No back-to-back entry allowed."
        super()._init_(self.message)

class VisitorIntervalError(Exception):
    def _init_(self, minutes):
        self.message = f"Visitors must wait at least {minutes} minutes before a new entry."
        super()._init_(self.message)

def main():
    filename = "visitors.txt"

    # Ensure the file exists  
    try:
        with open(filename, "r", encoding="utf-8") as rf:
            pass
    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as wf:
            pass

    user = input("Enter visitor name: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as rf:
            lines = rf.readlines()
            last_line = lines[-1].strip() if lines else None

            if last_line:
                last_name, last_time_str = last_line.split(" | ")
                last_time = datetime.strptime(last_time_str, "%Y-%m-%d %H:%M:%S")

                # Check duplicate name
                if user == last_name:
                    raise DuplicateVisitorError(user)

                # Check 5-minute interval
                if datetime.now() - last_time < timedelta(minutes=5):
                    raise VisitorIntervalError(5)

        # Append new visitor with timestamp
        with open(filename, "a", encoding="utf-8") as af:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            af.write(f"{user} | {timestamp}\n")

        print("Visitor added successfully.")

    except (DuplicateVisitorError, VisitorIntervalError) as e:
        print("Error:", e)

if _name_ == "_main_":
    main()