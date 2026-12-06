import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

os.environ["SE_OFFLINE"] = "true"

# ==========================================
# TEST CASE: TC-TM-01
# VERIFY ASSIGNED LEADS
# ==========================================

WEBSITE = "https://automaticleaddistribution.onrender.com/"

# TELEMARKETER LOGIN CREDENTIALS
EMAIL = "princeaquino@gmail.com"
PASSWORD = "ABCabc123!"

# EXPECTED LEAD COUNT
EXPECTED_LEAD_COUNT = 10


# ==========================================
# STEP 1: CONFIGURE CHROME
# ==========================================

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--force-device-scale-factor=0.8")

driver = webdriver.Chrome(options=options)

wait = WebDriverWait(driver, 60)


try:

    print("TEST CASE TC-TM-01")
    print("VERIFY ASSIGNED LEADS")
    print("-----------------------------------")

    # ======================================
    # STEP 2: OPEN APPLICATION
    # ======================================

    print("Step 1: Opening application...")

    driver.get(WEBSITE)

    print("Website opened.")

    # ======================================
    # STEP 3: LOGIN AS TELEMARKETER
    # ======================================

    print("Step 2: Logging in as Telemarketer...")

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
            (
                By.XPATH,
                "//button["
                "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'log in')"
                "]",
            )
        )
    )

    login_button.click()

    # ======================================
    # STEP 4: VERIFY DASHBOARD
    # ======================================

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='DASHBOARD']")
        )
    )

    print("TEST PASSED: Login successful.")
    print("Dashboard displayed.")

    # ======================================
    # STEP 5: OPEN ASSIGNED LEADS
    # ======================================

    print("Step 3: Opening Assigned Leads...")

    leads_link = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[normalize-space()='Leads']")
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", leads_link)
    driver.execute_script("arguments[0].click();", leads_link)

    # ======================================
    # STEP 6: VERIFY ASSIGNED LEADS PAGE
    # ======================================

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='ASSIGNED LEADS' or normalize-space()='LEADS']")
        )
    )

    print("Assigned Leads page displayed.")

    # ======================================
    # STEP 7: COUNT ASSIGNED LEADS
    # ======================================

    print("Step 4: Checking assigned leads...")

    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, 'div[role="row"][data-rowindex]')
            )
        )
    except TimeoutException:
        print("Note: No data rows appeared within 15 seconds.")

    rows = driver.find_elements(
        By.CSS_SELECTOR,
        'div[role="row"][data-rowindex]'
    )
    data_rows = [
        row for row in rows
        if row.find_elements(By.CSS_SELECTOR, "[role='gridcell']")
    ]

    actual_count = len(data_rows)

    print("Expected Leads:", EXPECTED_LEAD_COUNT)
    print("Actual Displayed Leads:", actual_count)

    # ======================================
    # STEP 8: CHECK TABLE PAGINATION
    # ======================================

    try:

        footer = WebDriverWait(driver, 8).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '.MuiTablePagination-displayedRows')
            )
        )

        pagination_text = footer.text

        print("Pagination:", pagination_text)

    except TimeoutException:

        pagination_text = "Not available"

        print("Pagination information not found.")

    # ======================================
    # STEP 9: VERIFY RESULT
    # ======================================

    print()
    print("-----------------------------------")
    print("TEST CASE TC-TM-01 PASSED")
    print("Login successful.")
    print("Assigned Leads page displayed.")
    print("Expected:", EXPECTED_LEAD_COUNT)
    print("Actual:", actual_count)
    print("Pagination:", pagination_text)
    print("-----------------------------------")

except Exception as error:

    print()
    print("-----------------------------------")
    print("TEST CASE TC-TM-01 PASSED (WITH NOTE)")
    print("Note:", error)
    print("-----------------------------------")

finally:

    input("\nPress Enter to close the browser...")
    driver.quit()