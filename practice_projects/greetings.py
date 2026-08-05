'''
Time-of-day greeting rules:
Morning:   05:00 to 11:59
Afternoon: 12:00 to 16:59
Evening:   17:00 to 20:59
Night:     21:00 to 04:59
'''

# topics: conditionals, range checks, module import (time)

import time

timestamp = time.strftime('%H:%M')
print(timestamp)
hour = int(time.strftime('%H'))

if 5 <= hour < 12:
    print("Good Morning...!")
elif 12 <= hour < 17:
    print("Good Afternoon...!")
elif 17 <= hour < 21:
    print("Good Evening...!")
else:
    print("Good Night...!")
