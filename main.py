from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# 1️⃣ Start Chrome
driver = webdriver.Chrome()
driver.get("https://odoo.jeevee.com/")

wait = WebDriverWait(driver, 15)  # general wait object

# 2️⃣ Login
id_input = wait.until(EC.presence_of_element_located(
    (By.XPATH, "/html/body/div[1]/main/div/div/div/form/div[1]/input")))
id_input.send_keys("sahil.acharya@jeeveehealth.com.np")


password_input = wait.until(EC.presence_of_element_located(
    (By.XPATH, '//*[@id="password"]')))
password_input.send_keys("Acr9823681553@")

login_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '//*[@id="wrapwrap"]/main/div/div/div/form/div[3]/button')))
login_btn.click()

# 3️⃣ Navigate to Inventory → Operations → Transfer
main_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/header/nav/div[1]')))
main_btn.click()

inventory_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/header/nav/div[1]/div/a[10]/img')))
inventory_btn.click()

operations_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/header/nav/div[2]/div[1]/button')))
operations_btn.click()

transfer_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/header/nav/div[2]/div[1]/div/a[3]')))
transfer_btn.click()

# 4️⃣ Click New Transfer
new_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/div[1]/div/div[1]/div[2]/div[1]/div/div/button[1]/span')))
new_btn.click()

# 5️⃣ Fill Operation Type
operation_type_input = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/div[1]/div/div/div[2]/div/div[1]/div[2]/div[3]/div[1]/div[2]/div[2]/div/div[1]/div/div/input')))
operation_type_input.send_keys("int", Keys.TAB)

# 6️⃣ Fill Source Location
source_location_input = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/div[1]/div/div/div[2]/div/div[1]/div[2]/div[3]/div[1]/div[4]/div[2]/div/div[1]/div/div/input')))
source_location_input.clear()
source_location_input.send_keys("wa", Keys.TAB)

# 7️⃣ Fill Destination Location
dest_location_input = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/div[1]/div/div/div[2]/div/div[1]/div[2]/div[3]/div[1]/div[5]/div[2]/div/div[1]/div/div/input')))
dest_location_input.clear()
dest_location_input.send_keys("loss", Keys.TAB)

# 8️⃣ Click Save
save_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '/html/body/div[1]/div/div/div[1]/div/div[1]/ol/li[2]/div/div/button[1]/i')))
save_btn.click()


time.sleep(10)

print("Transfer saved successfully!")


# 9️⃣ Optional: close browser
# driver.quit()
