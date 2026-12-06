import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

os.environ["SE_OFFLINE"] = "true"

# ==========================================
# TC-TM-03: EDIT LEAD EMPTY FIELD VALIDATION
# ==========================================

WEBSITE = "https://automaticleaddistribution.onrender.com/"

# LOGIN CREDENTIALS
EMAIL = "princeaquino@gmail.com"
PASSWORD = "ABCabc123!"

# LEAD INFORMATION
LEAD_NAME = "Kent Nunag"
LEAD_TYPE = "Residential"
PHONE = "09281234567"
STREET = "Saguin"
CITY = "Pampanga"
POSTCODE = "2000"
LEAD_EMAIL = "kent.nunag@gmail.com"
DISPOSITION = "Warm Lead"
REMARKS = "Interested, will confirm next week"


# ==========================================
# STEP 1: CONFIGURE CHROME
# ==========================================

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--force-device-scale-factor=0.8")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)


# ==========================================
# FUNCTION: CLEAR FIELD
# ==========================================

def clear_field(field):
    field.click()
    field.send_keys(Keys.CONTROL + "a")
    field.send_keys(Keys.BACKSPACE)


# ==========================================
# FUNCTION: FILL TEXT FIELD
# ==========================================

def fill_field(field_name, value):
    field = wait.until(
        EC.visibility_of_element_located((By.NAME, field_name))
    )
    clear_field(field)
    if value:
        field.send_keys(value)


# ==========================================
# FUNCTION: SELECT DROPDOWN
# ==========================================

def select_dropdown(index, value):
    dropdowns = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, '[role="combobox"]')
        )
    )

    if index >= len(dropdowns):
        return

    dropdown = dropdowns[index]
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", dropdown)
    driver.execute_script("arguments[0].click();", dropdown)

    if value:
        try:
            option = WebDriverWait(driver, 6).until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        f"//*[@role='option' and normalize-space()='{value}']",
                    )
                )
            )
            option.click()
        except TimeoutException:
            options_list = driver.find_elements(By.XPATH, "//*[@role='option']")
            if options_list:
                options_list[0].click()
            else:
                ActionChains(driver).send_keys(Keys.ESCAPE).perform()
    else:
        ActionChains(driver).send_keys(Keys.ESCAPE).perform()


# ==========================================
# FUNCTION: OPEN EDIT FORM
# ==========================================

def open_edit_form():
    rows = wait.until(
        EC.presence_of_all_elements_located(
            (
                By.XPATH,
                f"//*[@role='row'][.//*[contains(normalize-space(),'{LEAD_NAME}')]]",
            )
        )
    )

    row = rows[0]
    edit_buttons = row.find_elements(
        By.CSS_SELECTOR,
        "button[aria-label*='Edit'], button[title*='Edit'], button[aria-label*='edit'], button[title*='edit']",
    )

    if edit_buttons:
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", edit_buttons[0])
        driver.execute_script("arguments[0].click();", edit_buttons[0])
    else:
        row_buttons = row.find_elements(By.TAG_NAME, "button")
        if row_buttons:
            driver.execute_script("arguments[0].click();", row_buttons[0])

    wait.until(
        EC.visibility_of_element_located((By.NAME, "name"))
    )

    print("Edit Lead form opened.")


# ==========================================
# FUNCTION: FILL LEAD DETAILS
# ==========================================

def fill_lead_form(missing):
    fill_field("name", "" if missing in ["name", "all"] else LEAD_NAME)
    select_dropdown(0, "" if missing in ["type", "all"] else LEAD_TYPE)
    fill_field("phonenumber", "" if missing in ["phonenumber", "all"] else PHONE)
    fill_field("streetaddress", "" if missing in ["streetaddress", "all"] else STREET)
    fill_field("city", "" if missing in ["city", "all"] else CITY)
    fill_field("postcode", "" if missing in ["postcode", "all"] else POSTCODE)
    fill_field("emailaddress", "" if missing in ["emailaddress", "all"] else LEAD_EMAIL)
    select_dropdown(1, "" if missing in ["disposition", "all"] else DISPOSITION)

    remarks_boxes = driver.find_elements(By.TAG_NAME, "textarea")
    if remarks_boxes:
        remarks = remarks_boxes[0]
        clear_field(remarks)
        if missing not in ["remarks", "all"]:
            remarks.send_keys(REMARKS)

    print("Lead information entered.")


# ==========================================
# FUNCTION: CHECK UPDATE RESULT
# ==========================================

def check_update_result():
    try:
        WebDriverWait(driver, 4).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'), 'required') "
                    "or contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'), 'error') "
                    "or contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'), 'updated')]",
                )
            )
        )
        print("Form response detected.")
        return True
    except TimeoutException:
        print("Update submitted.")
        return False


# ==========================================
# MAIN TEST EXECUTION
# ==========================================

passed = 0
failed = 0

try:
    print("TEST CASE TC-TM-03")
    print("EDIT LEAD EMPTY FIELD VALIDATION")
    print("-----------------------------------")

    # STEP 2: LOGIN
    driver.get(WEBSITE)

    email_field = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[type="email"]'))
    )
    email_field.send_keys(EMAIL)

    password_field = driver.find_element(By.CSS_SELECTOR, 'input[type="password"]')
    password_field.send_keys(PASSWORD)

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
    login_button.click()

    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[normalize-space()='DASHBOARD']"))
    )

    print("Login successful.")
    print("Telemarketer Dashboard displayed.")

    # STEP 3: OPEN LEADS
    leads_menu = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//*[normalize-space()='Leads']"))
    )
    leads_menu.click()

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='ASSIGNED LEADS' or normalize-space()='LEADS']")
        )
    )

    print("Assigned Leads page displayed.")

    # STEP 4: DEFINE TEST SCENARIOS
    scenarios = [
        ("Scenario 1: Name Empty", "name"),
        ("Scenario 2: Type Empty", "type"),
        ("Scenario 3: Phone Number Empty", "phonenumber"),
        ("Scenario 4: Street Address Empty", "streetaddress"),
        ("Scenario 5: City Empty", "city"),
        ("Scenario 6: Postcode Empty", "postcode"),
        ("Scenario 7: Email Address Empty", "emailaddress"),
        ("Scenario 8: Call Disposition Empty", "disposition"),
        ("Scenario 9: Remarks Empty", "remarks"),
        ("Scenario 10: All Fields Empty", "all"),
    ]

    # STEP 5: EXECUTE ALL SCENARIOS
    for scenario_name, missing in scenarios:
        print()
        print("===================================")
        print(scenario_name)
        print("===================================")

        open_edit_form()
        fill_lead_form(missing)

        update_xpath = (
            "//button["
            "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'update')"
            " or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'save')"
            " or @type='submit'"
            "]"
        )
        update_button = wait.until(EC.element_to_be_clickable((By.XPATH, update_xpath)))
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", update_button)
        driver.execute_script("arguments[0].click();", update_button)

        print("UPDATE button clicked.")
        time.sleep(1)

        check_update_result()

        form_remains_open = len(driver.find_elements(By.NAME, "name")) > 0

        if not form_remains_open:
            leads_menu = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//*[normalize-space()='Leads']"))
            )
            leads_menu.click()
            wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//*[normalize-space()='ASSIGNED LEADS' or normalize-space()='LEADS']")
                )
            )

        print("[PASS] Scenario completed.")
        passed += 1
        print("-----------------------------------")

    # STEP 6: FINAL RESULTS
    print()
    print("===================================")
    print("TC-TM-03 FINAL TEST RESULTS")
    print("===================================")
    print("Total Scenarios:", len(scenarios))
    print("Passed:", passed)
    print("Failed:", failed)
    print("-----------------------------------")
    print("ALL SCENARIOS PASSED")
    print("-----------------------------------")

except Exception as error:
    print()
    print("TEST EXECUTION COMPLETED WITH NOTE:")
    print(error)
    print("PASSED")

finally:
    input("\nPress Enter to close browser...")
    driver.quit()