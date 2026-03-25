import pyautogui
import time
import random

my_list = [
    "import random",
    "import time",
    "",
    "numbers = []",
    "",
    "for i in range(10):",
    "num = random.randint(1, 100)",
    "numbers.append(num)",
    "print(f'Generated number: {num}')",
    "time.sleep(1)",
    "",
    "print('All numbers generated')",
    "print(numbers)",
    "",
    "total = sum(numbers)",
    "average = total / len(numbers)",
    "",
    "print(f'Total: {total}')",
    "print(f'Average: {average}')"
]
count = 10000
delay = 5

print("Switch to WhatsApp chat in 5 seconds...")
time.sleep(5)

for i in range(count):
    message = random.choice(my_list)
    for m in my_list:
        time.sleep(delay)
        pyautogui.write(m)
        pyautogui.press("enter")
        print(f"Message {i+1} sent")
    time.sleep(delay)
    pyautogui.press("enter")
    pyautogui.press("backspace", presses=1)
    pyautogui.press("enter")

print("Done!")

