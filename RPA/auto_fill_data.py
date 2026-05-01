import mysql.connector
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# ----------------- MySQL Setup -----------------
# Make sure MySQL is running and "civicfix" database exists
conn = mysql.connector.connect(
    host="localhost",    # or your MySQL server
    user="github",         # change if you set different user
    password=" ", # change to your MySQL password
    database="civicfix"  # create database civicfix in MySQL first
)
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
CREATE TABLE IF NOT EXISTS complaints (
    id INT AUTO_INCREMENT PRIMARY KEY,
    area_type VARCHAR(50),
    department VARCHAR(100),
    category VARCHAR(100),
    mobile VARCHAR(15),
    name VARCHAR(100),
    description TEXT,
    file_path VARCHAR(255),
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')
conn.commit()

# ----------------- Selenium Automation -----------------
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("file:///C:/Dont touch me !!!/GIthub/CivicFix/CivicFix/RPA/complaint_form.html")  # update path

# Wait & click radio button (शहरी)
radio_button = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//input[@type='radio' and contains(@value,'शहरी')]"))
)
radio_button.click()
area_type = "शहरी"

# Select department
dept_dropdown = Select(driver.find_element(By.NAME, "department"))
dept_dropdown.select_by_visible_text("स्वच्छता")
department = "स्वच्छता"

# Select category
cat_dropdown = Select(driver.find_element(By.NAME, "complaint_category"))
cat_dropdown.select_by_visible_text("कचरा")
category = "कचरा"

# Fill fields
mobile = "9876543210"
name = "राम कुमार"
desc = "मेरे इलाके में कचरे का ढेर लगा हुआ है।"
file_path = "C:\\Dont touch me !!!\\GIthub\\CivicFix\\CivicFix\\RPA\\testimg.jpg"

driver.find_element(By.NAME, "mobile").send_keys(mobile)
driver.find_element(By.NAME, "name").send_keys(name)
driver.find_element(By.NAME, "description").send_keys(desc)
driver.find_element(By.NAME, "file_upload").send_keys(file_path)

# Submit
driver.find_element(By.XPATH, "//input[@type='submit']").click()

# ----------------- Save to Database -----------------
cursor.execute('''
INSERT INTO complaints (area_type, department, category, mobile, name, description, file_path)
VALUES (%s, %s, %s, %s, %s, %s, %s)
''', (area_type, department, category, mobile, name, desc, file_path))

conn.commit()
print("✅ Complaint stored successfully in MySQL!")

# ----------------- Close -----------------
time.sleep(5)
driver.quit()
conn.close()
