from datetime import date, timedelta

def days_done(checkins, resolution):
    count1 = 0
    count2 = 0
    count3 = 0
    count4 = 0
    count5 = 0
    count6 = 0
    count7 = 0
    count8 = 0
    count9 = 0
    count10 = 0
    unique_checks = []

    for x in checkins:
        if (x[0], x[1]) not in unique_checks:
            unique_checks.append((x[0], x[1]))
        else:
            continue

        if x[1] == 'read':
            count1 += 1
        elif x[1] == 'gym':
            count2 += 1
        elif x[1] == 'code':
            count3 += 1
        elif x[1] == 'walk':
            count4 += 1
        elif x[1] == 'swim':
            count5 += 1
        elif x[1] == 'yoga':
            count6 += 1
        elif x[1] == 'stretch':
            count7 += 1
        elif x[1] == 'floss':
            count8 += 1
        elif x[1] == 'chess':
            count9 += 1
        elif x[1] == 'hike':
            count10 += 1

    if resolution == 'read':
        return count1
    elif resolution == 'gym':
        return count2
    elif resolution == 'code':
        return count3
    elif resolution == 'walk':
        return count4
    elif resolution == 'swim':
        return count5
    elif resolution == 'yoga':
        return count6
    elif resolution == 'stretch':
        return count7
    elif resolution == 'floss':
        return count8
    elif resolution == 'chess':
        return count9
    elif resolution == 'hike':
        return count10
    else:
        return 0


def daily_streaks(checkins, resolution, today):
    streak = 0
    previous_date = None
    longest = 0
    current = 0
    last_streak = 0
    last_date = ""


    yesterday = str(date.fromisoformat(today) - timedelta(days=1))#!!!!!
    new_checkins = []

    for c in checkins:
        new_checkins.append(c)

    new_checkins.sort()
    previous_checkin = None
    for c in new_checkins:
        if c[1] == resolution and c[0] != previous_checkin and c[0] <= today:
            current_date = date.fromisoformat(c[0])
            if previous_date is not None and current_date == previous_date + timedelta(days=1):
                streak += 1
            else:
                streak = 1
            if streak > longest:
                longest = streak

            last_date = c[0]
            last_streak = streak
            previous_date = current_date
            previous_checkin = c[0]

    if last_date == today or last_date == yesterday:
        current = last_streak

    return (longest, current)

def freeze_streaks(checkins, resolution, today):
    streak = 0
    previous_date = None
    longest = 0
    current = 0
    last_streak = 0
    last_date = ""
    freeze_months = []
    yesterday_frozen = False
    yesterday = str(date.fromisoformat(today) - timedelta(days=1))
    new_checkins = []

    for c in checkins:
        new_checkins.append(c)

    new_checkins.sort()

    previous_checkin = None

    for c in new_checkins:
        if c[1] == resolution and c[0] != previous_checkin and c[0] <= today:
            current_date = date.fromisoformat(c[0])

            if previous_date is not None:
                missed_date = previous_date + timedelta(days=1)

                while missed_date < current_date:
                    month = (missed_date.year, missed_date.month)

                    if month not in freeze_months:
                        freeze_months.append(month)
                        if missed_date == date.fromisoformat(yesterday):
                            yesterday_frozen = True
                        
                    else:
                        streak = 0
                    

                    missed_date += timedelta(days=1)

            streak += 1

            if streak > longest:
                longest = streak

    

                
        
                    
        

        

            last_date = c[0]#Saves the date of the current check-in.
            last_streak = streak
            previous_date = current_date
            previous_checkin = c[0]
    if previous_date is not None:
        missed_date = previous_date + timedelta(days=1)

        while missed_date < date.fromisoformat(today):
            month = (missed_date.year, missed_date.month)

            if month not in freeze_months:
                freeze_months.append(month)
                if missed_date == date.fromisoformat(yesterday):
                    yesterday_frozen = True
            else:
                streak = 0

            missed_date += timedelta(days=1)

    if last_date == today or last_date == yesterday or yesterday_frozen:
        current = last_streak

    return (longest, current)


            