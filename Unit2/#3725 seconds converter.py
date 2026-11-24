#3725 seconds converter
num = int(input("Enter a second into converter: "))
minute = num//60
seconds = num%60
hour = minute//60
actual_minute = minute%60
print (f"{hour:02d}:{actual_minute:02d}:{seconds:02d}")