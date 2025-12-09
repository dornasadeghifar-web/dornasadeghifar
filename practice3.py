events = {
    "1/1": "new year",
    "1/20": "clear air day",
    "2/11": "imam's birthday",
    "3/21": "nowruz",
    "4/1": "natural day",
    "5/15": "family day",
    "6/5": "woman's day",
    "7/27": "international friendship day",
    "9/5": "dad's day",
    "12/25": "christmas"
}
print("events calender : ")
date = input("enter your month and day (3/21) : ")
if date in events:
    print("the events of this date : ", events[date])
else:
    print("there is not events.")