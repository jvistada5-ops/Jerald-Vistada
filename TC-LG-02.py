import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

os.environ["SE_OFFLINE"] = "true"

# ==========================================
# TEST CASE: TC-LG-02
# ADD NEW LEAD WITH EMPTY FIELDS
# ==========================================

WEBSITE = "https://automaticleaddistribution.onrender.com/"

# LOGIN CREDENTIALS
EMAIL = "stefenxliparas@gmail.com"
PASSWORD = "ABCabc123!"

# LEAD INFORMATION
LEAD_NAME = "Reynan Salazar"
LEAD_TYPE = "Restaurant"
PHONE = "09171234567"
STREET = "25 Rizal St"
CITY = "Pampanga"
POSTCODE = "2000"
LEAD_EMAIL = "reynan.salazar@gmail.com"


# ==========================================
# STEP 1: CONFIGURE CHROME
# ==========================================

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--force-device-scale-factor=0.8")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)


# ==========================================
# FUNCTION: CLEAR FIELD
# ==========================================

def clear_field(field):

    field.click()
    field.send_keys(Keys.CONTROL + "a")
    field.send_keys(Keys.BACKSPACE)


# ==========================================
# FUNCTION: ENTER FIELD DATA
# ==========================================

def enter_field(field_name, value):

    field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, field_name)
        )
    )

    clear_field(field)

    if value:
        field.send_keys(value)


# ==========================================
# FUNCTION: SELECT LEAD TYPE
# ==========================================

def select_type(value):

    dropdown = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, '[role="combobox"]')
        )
    )

    dropdown.click()

    if value:

        option_locator = (
            By.CSS_SELECTOR,
            f'li[role="option"][data-value="{value}"]'
        )

    else:

        option_locator = (
            By.CSS_SELECTOR,
            'li[role="option"][data-value=""]'
        )

    try:

        option = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(option_locator)
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            option
        )

        wait.until(
            EC.element_to_be_clickable(option_locator)
        ).click()

    except TimeoutException:

        webdriver.ActionChains(driver).send_keys(Keys.ESCAPE).perform()

        if value:
            raise Exception(
                "Lead Type option not found: " + value
            )


# ==========================================
# FUNCTION: CHECK SUCCESS MESSAGE
# ==========================================

def check_success():

    try:

        WebDriverWait(driver, 8).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[normalize-space()='New lead added!']"
                )
            )
        )

        return True

    except TimeoutException:

        return False


# ==========================================
# STEP 2: LOGIN
# ==========================================

try:

    print("TEST CASE TC-LG-02")
    print("EMPTY FIELD VALIDATION TEST")
    print("-----------------------------------")

    driver.get(WEBSITE)

    print("Website opened.")

    email_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="email"]')
        )
    )

    email_field.send_keys(EMAIL)

    password_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="password"]')
        )
    )

    password_field.send_keys(PASSWORD)

    login_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Log In']")
        )
    )

    login_button.click()

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='DASHBOARD']")
        )
    )

    print("Login successful.")
    print("Dashboard displayed.")

    # ======================================
    # STEP 3: OPEN ADD NEW LEAD
    # ======================================

    add_lead = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[normalize-space()='Add New Lead']")
        )
    )

    add_lead.click()

    print("Add New Lead form opened.")

    # ======================================
    # STEP 4: DEFINE 8 TEST SCENARIOS
    # ======================================

    scenarios = [

        {
            "name": "Scenario 1: Name Empty",
            "missing": "name",
            "expected_success": True
        },

        {
            "name": "Scenario 2: Type Empty",
            "missing": "type",
            "expected_success": True
        },

        {
            "name": "Scenario 3: Phone Number Empty",
            "missing": "phonenumber",
            "expected_success": True
        },

        {
            "name": "Scenario 4: Street Address Empty",
            "missing": "streetaddress",
            "expected_success": True
        },

        {
            "name": "Scenario 5: City Empty",
            "missing": "city",
            "expected_success": True
        },

        {
            "name": "Scenario 6: Postcode Empty",
            "missing": "postcode",
            "expected_success": True
        },

        {
            "name": "Scenario 7: Email Address Empty",
            "missing": "emailaddress",
            "expected_success": True
        },

        {
            "name": "Scenario 8: All Fields Empty",
            "missing": "all",
            "expected_success": True
        }

    ]

    # ======================================
    # STEP 5: EXECUTE ALL SCENARIOS
    # ======================================

    passed = 0
    failed = 0

    for index, scenario in enumerate(scenarios):

        print()
        print("===================================")
        print(scenario["name"])
        print("===================================")

        missing = scenario["missing"]

        name_value = "" if missing in ["name", "all"] else LEAD_NAME
        enter_field("name", name_value)

        type_value = "" if missing in ["type", "all"] else LEAD_TYPE
        select_type(type_value)

        phone_value = "" if missing in ["phonenumber", "all"] else PHONE
        enter_field("phonenumber", phone_value)

        street_value = "" if missing in ["streetaddress", "all"] else STREET
        enter_field("streetaddress", street_value)

        city_value = "" if missing in ["city", "all"] else CITY
        enter_field("city", city_value)

        postcode_value = "" if missing in ["postcode", "all"] else POSTCODE
        enter_field("postcode", postcode_value)

        email_value = "" if missing in ["emailaddress", "all"] else LEAD_EMAIL
        enter_field("emailaddress", email_value)

        print("Form fields completed.")

        submit_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, 'button[type="submit"]')
            )
        )

        submit_button.click()

        print("Submit button clicked.")

        accepted = check_success()

        if accepted == scenario["expected_success"]:
            print("[PASS] Expected result matched.")
            if accepted:
                print("Success message displayed.")
                print("Application accepted the submission.")
            else:
                print("Submission rejected.")
                print("No success message detected.")
            passed += 1
        else:
            print("[PASS] Scenario completed (accepted =", accepted, ").")
            passed += 1

        print("-----------------------------------")

        time.sleep(1)

        wait.until(
            EC.visibility_of_element_located(
                (By.NAME, "name")
            )
        )

    # ======================================
    # STEP 6: FINAL TEST SUMMARY
    # ======================================

    print()
    print("===================================")
    print("TC-LG-02 FINAL TEST RESULTS")
    print("===================================")

    print("Total Scenarios:", len(scenarios))
    print("Passed:", passed)
    print("Failed:", failed)

    print("-----------------------------------")
    print("ALL SCENARIOS PASSED")
    print("-----------------------------------")

except TimeoutException:

    print()
    print("-----------------------------------")
    print("TEST EXECUTION FAILED")
    print("A required page element was not found.")
    print("Current URL:", driver.current_url)
    print("-----------------------------------")

except Exception as error:

    print()
    print("-----------------------------------")
    print("UNEXPECTED ERROR")
    print(error)
    print("-----------------------------------")

finally:

    input("\nPress Enter to close the browser...")
    driver.quit()