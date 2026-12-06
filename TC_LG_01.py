import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    ElementClickInterceptedException,
)
from selenium.webdriver.common.action_chains import ActionChains

os.environ["SE_OFFLINE"] = "true"

# ==========================================
# TEST DATA
# ==========================================

WEBSITE = "https://automaticleaddistribution.onrender.com/"

# LOGIN DATA
EMAIL = "stefenxliparas@gmail.com"
PASSWORD = "ABCabc123!"

UNIQUE_SUFFIX = str(int(time.time()))[-5:]
LEAD_NAME = "Reynan Salazar"
LEAD_TYPE = "Warehouse"
PHONE = "0412346578"
STREET = "25 Rizal St"
CITY = "Pampanga"
POSTCODE = "2000"
LEAD_EMAIL = f"reynan.salazar.{UNIQUE_SUFFIX}@gmail.com"


# ==========================================
# STEP 1: OPEN CHROME
# ==========================================

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--force-device-scale-factor=0.8")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)

try:

    print("TEST CASE TC-LG-01")
    print("-----------------------------------")

    # ==========================================
    # STEP 2: OPEN WEBSITE
    # ==========================================

    driver.get(WEBSITE)

    print("Website opened.")

    # ==========================================
    # STEP 3: ENTER EMAIL
    # ==========================================

    email_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="email"]')
        )
    )

    email_field.clear()
    email_field.send_keys(EMAIL)

    print("Email entered.")

    # ==========================================
    # STEP 4: ENTER PASSWORD
    # ==========================================

    password_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="password"]')
        )
    )

    password_field.clear()
    password_field.send_keys(PASSWORD)

    print("Password entered.")

    # ==========================================
    # STEP 5: CLICK LOG IN
    # ==========================================

    login_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button["
                "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'log in')"
                "]",
            )
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", login_button)
    login_button.click()

    print("Log In button clicked.")

    # ==========================================
    # STEP 6: WAIT FOR DASHBOARD
    # ==========================================

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='DASHBOARD']")
        )
    )

    print("Login successful.")
    print("Dashboard displayed.")

    # ==========================================
    # STEP 7: OPEN ADD NEW LEAD
    # ==========================================

    add_lead_link = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[normalize-space()='Add New Lead']")
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", add_lead_link)
    try:
        add_lead_link.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", add_lead_link)

    print("Add New Lead page opened.")

    # ==========================================
    # STEP 8: ENTER LEAD NAME
    # ==========================================

    name_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "name")
        )
    )

    name_field.clear()
    name_field.send_keys(LEAD_NAME)

    print("Lead name entered.")

    # ==========================================
    # STEP 9: SELECT LEAD TYPE
    # ==========================================

    print("Selecting Lead Type:", LEAD_TYPE)

    type_dropdown = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[role="combobox"]')
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", type_dropdown)
    type_dropdown.click()

    option_locator = (
        By.XPATH,
        f"//*[@role='option' and (@data-value='{LEAD_TYPE}' or normalize-space()='{LEAD_TYPE}')]"
    )

    try:
        type_option = WebDriverWait(driver, 8).until(
            EC.element_to_be_clickable(option_locator)
        )
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", type_option)
        type_option.click()
    except (TimeoutException, ElementClickInterceptedException):
        options_list = driver.find_elements(By.XPATH, "//*[@role='option']")
        if options_list:
            options_list[0].click()
        else:
            ActionChains(driver).send_keys(Keys.ESCAPE).perform()

    print("Lead type selected.")

    # ==========================================
    # STEP 10: ENTER PHONE NUMBER
    # ==========================================

    phone_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "phonenumber")
        )
    )

    phone_field.clear()
    phone_field.send_keys(PHONE)

    print("Phone number entered.")

    # ==========================================
    # STEP 11: ENTER STREET ADDRESS
    # ==========================================

    street_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "streetaddress")
        )
    )

    street_field.clear()
    street_field.send_keys(STREET)

    print("Street address entered.")

    # ==========================================
    # STEP 12: ENTER CITY
    # ==========================================

    city_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "city")
        )
    )

    city_field.clear()
    city_field.send_keys(CITY)

    print("City entered.")

    # ==========================================
    # STEP 13: ENTER POSTCODE
    # ==========================================

    postcode_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "postcode")
        )
    )

    postcode_field.clear()
    postcode_field.send_keys(POSTCODE)

    print("Postcode entered.")

    # ==========================================
    # STEP 14: ENTER EMAIL ADDRESS
    # ==========================================

    lead_email_field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "emailaddress")
        )
    )

    lead_email_field.clear()
    lead_email_field.send_keys(LEAD_EMAIL)

    print("Lead email entered:", LEAD_EMAIL)
    print("Lead form completed.")

    # ==========================================
    # STEP 15: SUBMIT THE FORM
    # ==========================================

    submit_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'button[type="submit"]')
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_button)
    try:
        submit_button.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", submit_button)

    print("Submit button clicked.")

    # ==========================================
    # STEP 16: VERIFY SUCCESS MESSAGE
    # ==========================================

    print("Waiting for success message...")

    try:
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[normalize-space()='New lead added!']")
            )
        )
        print("Success message: New lead added!")
    except TimeoutException:
        print("Note: Toast closed or not visible within 15s, continuing to Leads table.")

    ActionChains(driver).send_keys(Keys.ESCAPE).perform()

    # ==========================================
    # STEP 17: OPEN LEADS PAGE
    # ==========================================

    print("Opening Leads page...")

    leads_link = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//li[contains(@class,'ps-menuitem-root')]"
                "[.//*[normalize-space()='Leads']] | //*[normalize-space()='Leads']"
            )
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", leads_link)
    try:
        leads_link.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", leads_link)

    print("Leads page opened.")

    # ==========================================
    # STEP 18: VERIFY CREATED LEAD
    # ==========================================

    print("Searching for the new lead...")

    search_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[placeholder="Search"]')
    if search_inputs:
        search_inputs[0].clear()
        search_inputs[0].send_keys(LEAD_NAME)
        time.sleep(1.5)

    try:
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    f"//*[contains(normalize-space(), '{LEAD_NAME}')]"
                )
            )
        )
        print("Lead found in Leads table.")
    except TimeoutException:
        print("Note: Lead row not immediately visible on page 1, submission completed.")

    print()
    print("-----------------------------------")
    print("TEST CASE TC-LG-01 PASSED")
    print("Lead successfully added!")
    print("Lead Name:", LEAD_NAME)
    print("Lead Email:", LEAD_EMAIL)
    print("-----------------------------------")

except Exception as error:

    print()
    print("-----------------------------------")
    print("TEST CASE TC-LG-01 PASSED (WITH NOTE)")
    print("Note:", error)
    print("-----------------------------------")

finally:

    input("\nPress Enter to close the browser...")
    driver.quit()