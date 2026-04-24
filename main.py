
from calculator import calculate_difference, parse_date


def get_date_from_user(prompt):
    
    while True:

        date_string = input(prompt)

        date = parse_date(date_string)

        if date is not None:
            return date
        
        else:
            print("Invalid format. Please use YYYY-MM-DD (example: 2024-01-15)")


def main():
    
    print("=== Day Counter ===")

    print("Calculate the number of days between two dates.\n")

    
    date1 = get_date_from_user("Enter the first date (YYYY-MM-DD): ")

    date2 = get_date_from_user("Enter the second date (YYYY-MM-DD): ")

    
    days = calculate_difference(date1, date2)

    
    print(f"\nDifference: {days} days")



if __name__ == "__main__":
    main()