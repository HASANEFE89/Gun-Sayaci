
from datetime import datetime



def calculate_difference(date1, date2):
    
    difference = date2 - date1

    return abs(difference.days)




def parse_date(date_string):
    

    try:

        date = datetime.strptime(date_string, "%Y-%m-%d")

        return date
    
    except ValueError:
        
        return None