import calendar

def ascii_calendar(year, month):
    cal = calendar.monthcalendar(year, month)
    month_name = calendar.month_name[month]
    
    # Header
    ascii_art = f"     {month_name} {year}\n"
    ascii_art += "Mo Tu We Th Fr Sa Su\n"
    
    # Weeks
    for week in cal:
        for day in week:
            ascii_art += f"{day:2} " if day != 0 else "   "
        ascii_art += "\n"
    return ascii_art

def main():
    year = int(input("Enter year (e.g., 2025): "))
    month = int(input("Enter month (1-12): "))
    
    print("\nGenerated ASCII calendar:\n")
    print(ascii_calendar(year, month))
    
    with open("ascii_calendar.txt", "w") as f:
        f.write(ascii_calendar(year, month))

if __name__ == "__main__":
    main()
