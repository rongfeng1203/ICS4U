# Debug & Question log with ChatGPT: https://chatgpt.com/share/6b08f3d5-611c-83e9-9452-c3b273b3cc2b 
#Task 1: Number Tools with Arrays
seconds_list = [3725, 65, 3600, 0, 59]

# Convert each value into hours, minutes, and seconds.
# Use // and %.
for each_second in seconds_list:
    total_minutes = each_second//60
    hour = total_minutes//60
    minute = total_minutes%60
    second = each_second%60
    print(f"{each_second:02d}s={hour:02d}h:{minute:02d}m:{second:02d}s")

# Convert one value entered with input() to an integer.
seconds = int(input("Enter a whole number in seconds:"))#bug: put input(int()) LOL
print(f"You entered {seconds} seconds.")
# Show one example of a number limit or rounding issue.
result = 0.1 + 0.2
print(result)
print(result==0.3)#expected false because of float operations
# Use abs() with a small tolerance for a decimal comparison.
tolerence = 0.000001
print(abs(result-0.3)<tolerence)
#NEED TO REVIEW ABS SYNTAX, :02d, decimal places