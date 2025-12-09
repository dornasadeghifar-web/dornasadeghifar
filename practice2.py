from datetime import datetime 
import time 
while True:
    now = datetime.now()
    hour = now.hour
    minute = now.minute
    second = now.second
    micro = now.microsecond
    print(f"{hour:02d}:{minute:02d}:{second:02d}.{micro:06d}")
    time.sleep(1)