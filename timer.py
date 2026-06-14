import time
import winsound 

my_time = int(input("Enter your time in seconds: "))

for x in range( my_time, 0, -1):
    hours = int(x/3600) 
    minutes = int(x / 60) % 60
    seconds = int(x%60) 
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
    
print("TIME'S UP!")
for counter in range(0,20,1):
    winsound.Beep(1000,750)
    time.sleep(1)

