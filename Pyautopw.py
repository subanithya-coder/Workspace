#Automation using Pyautogui and Playwright
import pyautogui
from playwright.sync_api import sync_playwright
import time
import os
import pyperclip
import pytesseract
import re
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

#Step 1: Open Whatsapp Desktop application
pyautogui.press('win')
time.sleep(2)
pyautogui.write('WhatsApp')
pyautogui.press('enter')

#Step 2: Wait for the application to open and search for a recipient's recent chat
time.sleep(2)  # Wait for the application to load
while True:
    try:
        # Look for the recipient's chat by searching for their name
        recipient_name = "Automation"
        ss = pyautogui.screenshot()
        text = pytesseract.image_to_string(ss)
        if recipient_name in text:
            print(f"Found chat with {recipient_name}") 
            break
    except Exception as e:
        print(f"Error occurred: {e}")

#Step 3: Go to the search bar and type the recipient's name to open the chat
time.sleep(1)  # Wait for the application to load
pyautogui.hotkey('ctrl', 'f')  # Open search bar
time.sleep(1)

#if search bar already has text, clear it
pyautogui.hotkey('ctrl', 'a')  # Select all text in the search bar
pyautogui.press('backspace')  # Clear the search bar
time.sleep(1)

pyautogui.write(recipient_name)  # Type the recipient's name
pyautogui.press('enter')  # Press Enter to search

#Step 4: Wait for the chat to open and copy the last received message
time.sleep(1)  # Wait for the chat to open
pyautogui.moveTo(275, 307)  # Move the mouse to the chat area   
pyautogui.click()  # Click on the chat area to focus

#Step 5: Select and copy the last received message
time.sleep(1)
pyautogui.rightClick(1445, 488)  # Click on the chat area to focus

# Navigate to Copy
pyautogui.press('down', presses=2, interval=0.2)

# Select Copy
pyautogui.press('enter')
time.sleep(1)

message = pyperclip.paste()
print(message)

#Step 6: Extract Google Forms URL from the copied message using regex
url_pattern = r'https?://(?:forms\.gle/\S+|docs\.google\.com/forms/\S+)'

match = re.search(url_pattern, message)

if match:
    form_url = match.group(0).rstrip(".,;)")
    print("Google Form URL:", form_url)
else:
    print("No Google Form URL found.")

#Step 7: Extract each message from the chat, provided they follow a uniform format, and extract the Google Form URL from each message using regex
url, name, email, address, mobile, status = [
    line.strip()
    for line in message.splitlines()
    if line.strip()
]

#Step 8: Open the Google Form URL in a browser using Playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    #page.goto(form_url)
    page.goto("https://forms.gle/ZdFwRyFrpsaX4Z6V8", wait_until="domcontentloaded") 
    page.wait_for_timeout(5000)  # Wait for the form to load
    
    print("\nPage Content:")
    print(page.locator("body").inner_text()[:2000])

#Step 9: Fill out the form (example: fill in text fields)
    page.get_by_role("textbox", name="Name").fill(name)
    page.get_by_role("textbox", name="Email").fill(email)
    page.get_by_role("textbox", name="Address").fill(address)
    page.get_by_role("textbox", name="Phone Number").fill(mobile)
    page.get_by_role("textbox", name="Comments").fill(status)

#Step 10: Take a screenshot of the filled form and then Submit the form
    ss_form = page.screenshot(path="filled_form.png")
    print("Screenshot of the filled form saved as 'filled_form.png'.")

    #Submit the form
    page.get_by_role("button", name="Submit").click()

#Step 11: Wait for a few seconds to ensure the form is submitted before closing the browser
    page.wait_for_timeout(2000)  # Wait for 2 seconds before closing the browser
    #Take a screenshot of the final screen after submission
    ss_final = page.screenshot(path="final_screen.png") 

    time.sleep(2)  # Wait for 2 seconds before closing the browser
    browser.close()