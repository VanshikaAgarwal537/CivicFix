from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time

# Start Chrome with WebDriver Manager (no risky .exe download needed)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open your dummy form (replace with your local file or hosted link)
driver.get("file:///C:\Dont touch me !!!\GIthub\CivicFix\CivicFix\RPA")  # change path to your dummy form

# 1. Select radio button (शहरी)
driver.find_element(By.XPATH, "//input[@type='radio' and @value='शहरी']").click()

# 2. Select department: स्वच्छता
dept_dropdown = Select(driver.find_element(By.NAME, "department"))
dept_dropdown.select_by_visible_text("स्वच्छता")

# 3. Select complaint category: कचरा
cat_dropdown = Select(driver.find_element(By.NAME, "complaint_category"))
cat_dropdown.select_by_visible_text("कचरा")

# 4. Fill text fields
driver.find_element(By.NAME, "mobile").send_keys("9876543210")
driver.find_element(By.NAME, "name").send_keys("राम कुमार")
driver.find_element(By.NAME, "description").send_keys("मेरे इलाके में कचरे का ढेर लगा हुआ है। कृपया जल्द साफ करवाएं।")

# 5. Upload a file (give a real file path on your system)
driver.find_element(By.NAME, "file_upload").send_keys("C:/Users/YourName/Desktop/testfile.jpg")

# 6. Submit form
driver.find_element(By.XPATH, "//input[@type='submit']").click()

# Wait so you can see result
time.sleep(5)
driver.quit()