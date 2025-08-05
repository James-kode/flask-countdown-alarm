import time

def set_countdown():
    second = int(input("Enter amount of seconds:"))
    print('Countdown starts now...')
    temp = second
    while temp > 0:
        print(temp, end='\r')
        time.sleep(1)
        temp -= 1
    print("0")
    print("Countdown ended...")
    message = f"WOI UDAH {second} DETIK!!!"
    for char in message:
        print(char, end='', flush=True)
        time.sleep(0.1)
    print("\n")
    
    time.sleep(1)

print("==== Welcome to Countdown Timer ====")
first_run = True

while True:
    if first_run:
        choice = input("Do you want to set a countdown? (y/n): ")
        first_run = False
    else:
        choice = input("Do you want to set a countdown again? (y/n): ")
        
    if choice.lower() == 'y':
        set_countdown()
    elif choice.lower()== 'n':
        print('Exiting...')
        break
    else:
        print('Invalid choice. Please enter y or n.')