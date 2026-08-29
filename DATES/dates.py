import datetime

# day = datetime.date.today()
# print(day)

# match day:
#     case d if d.weekday() == 0:
#         print("Today is Monday")
#     case 2:
#         print("Today is Tuesday")
#     case 3:
#         print("Today is Wednesday")
#     case 4:
#         print("Today is Thursday")
#     case 5:
#         print("Today is Friday")
#     case 6:
#         print("Today is Saturday")
#     case 7:
#         print("Today is Sunday")
#     case _:
#         print("Invalid day")


# day = datetime.date.today()
# print(day)

# match day:
#     case d if day.day == 1:
#         print("Today is Monday")
#     case d if day.day == 2:
#         print("Today is Tuesday")
#     case d if day.day == 3:
#         print("Today is Wednesday")
#     case d if day.day == 4:
#         print("Today is Thursday")
#     case d if day.day == 5:
#         print("Today is Friday")
#     case d if day.day == 6:
#         print("Today is Saturday")
#     case d if day.day == 7:
#         print("Today is Sunday")
#     case _:
#         print("Invalid day")  

# ASSIGNMENT 1
import datetime

# def leapYear():
#     year = datetime.date.today().year
#     if ((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
#         print(f"{year} is a leap year")
#     else:
#         print(f"{year} is not a leap year")

# leapYear()

# ASSIGNMENT 2
# def publicHolidayNigeria():
#     """Find and display the next public holiday in Nigeria."""
#     today = datetime.date.today()
#     year = today.year

#     def easter_sunday(y):
#         a = y % 19
#         b = y // 100
#         c = y % 100
#         d = b // 4
#         e = b % 4
#         f = (b + 8) // 25
#         g = (b - f + 1) // 3
#         h = (19 * a + b - d - g + 15) % 30
#         i = c // 4
#         k = c % 4
#         l = (32 + 2 * e + 2 * i - h - k) % 7
#         m = (a + 11 * h + 22 * l) // 451
#         month = (h + l - 7 * m + 114) // 31
#         day = 1 + ((h + l - 7 * m + 114) % 31)
#         return datetime.date(y, month, day)

#     easter = easter_sunday(year)
#     holidays = [
#         (datetime.date(year, 1, 1), "New Year's Day"),
#         (easter - datetime.timedelta(days=2), "Good Friday"),
#         (easter + datetime.timedelta(days=1), "Easter Monday"),
#         (datetime.date(year, 5, 1), "Workers' Day"),
#         (datetime.date(year, 6, 12), "Democracy Day"),
#         (datetime.date(year, 10, 1), "Independence Day"),
#         (datetime.date(year, 12, 25), "Christmas Day"),
#         (datetime.date(year, 12, 26), "Boxing Day"),
#     ]

#     upcoming = [(date, name) for date, name in holidays if date >= today]
#     if not upcoming:
#         year += 1
#         easter = easter_sunday(year)
#         holidays = [
#             (datetime.date(year, 1, 1), "New Year's Day"),
#             (easter - datetime.timedelta(days=2), "Good Friday"),
#             (easter + datetime.timedelta(days=1), "Easter Monday"),
#             (datetime.date(year, 5, 1), "Workers' Day"),
#             (datetime.date(year, 6, 12), "Democracy Day"),
#             (datetime.date(year, 10, 1), "Independence Day"),
#             (datetime.date(year, 12, 25), "Christmas Day"),
#             (datetime.date(year, 12, 26), "Boxing Day"),
#         ]
#         upcoming = [(date, name) for date, name in holidays]

#     next_holiday = min(upcoming, key=lambda item: item[0])
#     print("Next public holiday in Nigeria is {} on {}".format(
#         next_holiday[1], next_holiday[0].strftime("%A, %B %d, %Y")
#     ))
#     return next_holiday

# publicHolidayNigeria()  

# #ASSIGNMENT 3
def next_weekday():
	"""Find and print the next weekday (tomorrow) using match statement."""
	today = datetime.date.today()
	tomorrow = today + datetime.timedelta(days=1)
	wd = tomorrow.weekday()  # 0=Monday .. 6=Sunday

	match wd:
		case 0:
			name = "Monday"
		case 1:
			name = "Tuesday"
		case 2:
			name = "Wednesday"
		case 3:
			name = "Thursday"
		case 4:
			name = "Friday"
		case 5:
			name = "Saturday"
		case 6:
			name = "Sunday"
		case _:
			name = "Unknown"

	print(f"Today: {today.strftime('%A, %B %d, %Y')}")
	print(f"Next weekday (tomorrow) is {name} ({tomorrow.strftime('%Y-%m-%d')})")


if __name__ == "__main__":
	next_weekday()
          

# import datetime


# today = datetime.date.today()

# # weekday1 = today.weekday()

# weekday2 = datetime.date.weekday(today)

# # print(weekday1)
# print(weekday2)

# match(weekday2):
#     case 0:
#         print("Today is Monday")
#     case 1: 
#         print("Today is Tuesday")
#     case 2:
#         print("Today is Wednesday")
#     case 3:
#         print("Today is Thursday")      
#     case 4: 
#         print("Today is Friday")
#     case 5:
#         print("Today is Saturday")
#     case 6:
#         print("Today is Sunday")
#     case _:
#         print("Invalid weekday")

# today = datetime.date.today()

# match(today):
#     case d if datetime.date(2026, 8, 5) == today:
#         print("Today is August 5, 2026: Wenesday")
#     case d if datetime.date(2026, 8, 5) == today + datetime.timedelta(days=1):  
#         print("Today is August 6, 2026: Thursday")
#     case d if datetime.date(2026, 8, 5) == today + datetime.timedelta(days=2): 
#         print("Today is August 7, 2026: Friday")
#     case _:
#         print("Today is not a special date")  


# import calendar
# import datetime

# # 1. Create date and datetime values
# print("1. Create date and datetime values")

# today = datetime.date.today()
# print("today:", today)

# specific_date = datetime.date(2026, 8, 5)
# print("specific_date:", specific_date)

# timestamp_date = datetime.date.fromtimestamp(1712246400)
# print("timestamp_date:", timestamp_date)

# iso_date = datetime.date.fromisoformat("2026-08-05")
# print("iso_date:", iso_date)

# now = datetime.datetime.now()
# print("now:", now)

# utc_now = datetime.datetime.utcnow()  
# print("utc_now:", utc_now)

# specific_datetime = datetime.datetime(2026, 8, 5, 14, 30, 0)
# print("specific_datetime:", specific_datetime)

# from_timestamp = datetime.datetime.fromtimestamp(1712246400)
# print("from_timestamp:", from_timestamp)

# iso_datetime = datetime.datetime.fromisoformat("2026-08-05T14:30:00")
# print("iso_datetime:", iso_datetime)

# parsed_datetime = datetime.datetime.strptime("05/08/2026 14:30", "%d/%m/%Y %H:%M")
# print("parsed_datetime:", parsed_datetime)

# combined = datetime.datetime.combine(specific_date, datetime.time(14, 30))
# print("combined:", combined)

# print("\n2. Modify dates and datetimes")

# tomorrow = today + datetime.timedelta(days=1)
# print("tomorrow:", tomorrow)

# yesterday = today - datetime.timedelta(days=1)
# print("yesterday:", yesterday)

# later = now + datetime.timedelta(hours=3, minutes=15)
# print("later:", later)

# earlier = now - datetime.timedelta(minutes=30)
# print("earlier:", earlier)

# replaced_date = specific_date.replace(day=1)
# print("replaced_date:", replaced_date)

# replaced_datetime = specific_datetime.replace(hour=9, minute=0)
# print("replaced_datetime:", replaced_datetime)

# interval = datetime.timedelta(days=7, hours=5)
# print("interval days:", interval.days)
# print("interval seconds:", interval.seconds)
# print("interval total seconds:", interval.total_seconds())

# print("\n3. Inspect date and datetime values")

# print("year:", specific_date.year)
# print("month:", specific_date.month)
# print("day:", specific_date.day)
# print("weekday (Mon=0):", specific_date.weekday())
# print("isoweekday (Mon=1):", specific_date.isoweekday())
# print("isocalendar:", specific_date.isocalendar())

# print("datetime date part:", specific_datetime.date())
# print("datetime time part:", specific_datetime.time())
# print("timestamp from datetime:", specific_datetime.timestamp())
# print("datetime isoformat:", specific_datetime.isoformat())
# print("datetime ctime:", specific_datetime.ctime())

# print("\n4. Formatting and parsing")

# print("formatted date:", specific_date.strftime("%Y-%m-%d"))
# print("formatted datetime:", specific_datetime.strftime("%d %b %Y %H:%M"))
# parsed = datetime.datetime.strptime("05-Aug-2026 14:30", "%d-%b-%Y %H:%M")
# print("parsed with strptime:", parsed)

# print("\n5. Timezone-aware operations")

# utc_zone = datetime.timezone.utc
# aware_dt = specific_datetime.replace(tzinfo=utc_zone)
# print("aware_dt:", aware_dt)

# local_dt = aware_dt.astimezone()
# print("local_dt:", local_dt)
# print("UTC offset:", local_dt.utcoffset())
# print("DST offset:", local_dt.dst())

# print("\n6. Calendar helpers")

# print("calendar weekday:", calendar.weekday(2026, 8, 5))
# first_weekday, month_days = calendar.monthrange(2026, 8)
# print("first weekday of August 2026:", first_weekday)
# print("days in August 2026:", month_days)
# print("2026 leap year?:", calendar.isleap(2026))