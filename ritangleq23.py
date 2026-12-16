def leapcheck(year):
    return year % 4 == 0

def month_days(month, year):
    if month == 2:
        return 29 if leapcheck(year) else 28
    return [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]

desirespecial = {
    "day": 7, 
    "month": 9, 
    "year": 9
    }

loopdate = {
    "day": 1, 
    "month": 1, 
    "year": 27
    }

# Step 1: list every date from 1/1/27 up to (not including) the target
dates = [loopdate.copy()]
while loopdate != desirespecial:
    
    loopdate["day"] += 1
    if loopdate["day"] > month_days(loopdate["month"], loopdate["year"]):
        loopdate["day"] = 1
        loopdate["month"] += 1
        if loopdate["month"] > 12:
            loopdate["month"] = 1
            loopdate["year"] = (loopdate["year"] + 1) % 100
    dates.append(loopdate.copy())



# Step 2: a birthday at position i matches if i + steps == N
truedates = []
for i, dt in enumerate(dates):
    steps = int(f"{dt['day']}{dt['month']}{dt['year']}")
    j = i + steps
    if j < len(dates) and dates[j] == desirespecial:
        truedates.append(dt)

print(truedates)



