date = {
    "dd": 28,
    "mm": 10,
    "yy": 26
}

streak = 0
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


startdate = {
    "dd1": 0,
    "mm1": 0,
    "yy1": 0
}


#checks for duplicate numbers in date, this works because a set will 
#only include one of each number and exclude any duplicates, if len<6 then theres duplicate

def dupecheck(date):
    datestr = f"{date['dd']:02d}{date['mm']:02d}{date['yy']:02d}"
    setofdates = set(datestr)
    if len(setofdates) < 6:
        return True
    else:
        return False


# we will retrieve the maximum streak and store the start and end date.
streakmax = [0, "", ""]  # [maxstreak, start, end]


#   TRUE RETURN FROM DUPECHECK MEANS REPEAT DATE, FALSE MEANS UNIQUE DATE
    

while not( date["yy"] == 99 and date["mm"] == 1 and date["dd"] == 1 ):
    status = False
    days[1] = 28 

    #checks for a leap year

    if date["yy"] % 4 == 0:
        days[1] = 29

    #main check now 
    status = dupecheck(date)

   

    if status == True:
        
        if streak == 0:
            startdate["dd1"] = date["dd"]
            startdate["mm1"] = date["mm"]
            startdate["yy1"] = date["yy"]
        streak += 1
    elif status == False:
        if streak > 0:
             if streak > streakmax[0]:
                streakmax[0] = streak
                        
                streakmax[1] = f"{startdate['dd1']:02d}{startdate['mm1']:02d}{startdate['yy1']:02d}"
                streakmax[2] = f"{date['dd']:02d}{date['mm']:02d}{date['yy']:02d}"
            
        streak = 0
   
    #iterates next date
    date["dd"] += 1

    if date["dd"] > days[date["mm"] - 1]:
        date["dd"] = 1
        date["mm"] += 1
        if date["mm"] > 12:
            date["mm"] = 1
            date["yy"] += 1


if streak > streakmax[0]:
    streakmax[0] = streak
    streakmax[1] = f"{startdate['dd1']:02d}{startdate['mm1']:02d}{startdate['yy1']:02d}"
    streakmax[2] = f"{date['dd']:02d}{date['mm']:02d}{date['yy']:02d}"    

print(streakmax[0], streakmax[1], streakmax[2])