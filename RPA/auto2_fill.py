from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("file:///C:\Dont touch me !!!\GIthub\CivicFix\CivicFix\RPA\complaint_form.html")  # update path

# Wait & click radio button (शहरी)
radio_button = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//input[@type='radio' and contains(@value,'शहरी')]"))
)
radio_button.click()

# Select department
dept_dropdown = Select(driver.find_element(By.NAME, "department"))
dept_dropdown.select_by_visible_text("स्वच्छता")

# Select category
cat_dropdown = Select(driver.find_element(By.NAME, "complaint_category"))
cat_dropdown.select_by_visible_text("कचरा")

# Fill fields
driver.find_element(By.NAME, "mobile").send_keys("9876543210")
driver.find_element(By.NAME, "name").send_keys("राम कुमार")
driver.find_element(By.NAME, "description").send_keys("मेरे इलाके में कचरे का ढेर लगा हुआ है।")

# Upload file
driver.find_element(By.NAME, "file_upload").send_keys("C:/Users/YourName/Desktop/testfile.jpg")

# Submit
driver.find_element(By.XPATH, "//input[@type='submit']").click()

time.sleep(5)
driver.quit()
