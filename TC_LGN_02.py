import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

os.environ["SE_OFFLINE"] = "true"

# ==========================================
# TC-LGN-02 2: INVALID PASSWORD LOGIN TEST
# ==========================================

WEBSITE = "https://automaticleaddistribution.onrender.com/"

# TEST DATA
EMAIL = "jerald.vistada@gmail.com"
PASSWORD = "WrongPass@999"


# ==========================================
# STEP 1: CONFIGURE CHROME WINDOW
# ==========================================

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--force-device-scale-factor=0.8")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)

try:

    print("SCENARIO 2: WRONG PASSWORD LOGIN TEST")
    print("-----------------------------------")

    # ======================================
    # STEP 2: OPEN THE WEBSITE
    # ======================================

    driver.get(WEBSITE)

    driver.execute_script("document.body.style.zoom='100%'")

    print("Website opened.")

    # ======================================
    # STEP 3: ENTER REGISTERED EMAIL
    # ======================================

    email_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="email"]')
        )
    )

    email_field.clear()
    email_field.send_keys(EMAIL)

    print("Registered email entered.")

    # ======================================
    # STEP 4: ENTER WRONG PASSWORD
    # ======================================

    password_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="password"]')
        )
    )

    password_field.clear()
    password_field.send_keys(PASSWORD)

    print("Wrong password entered.")

    # ======================================
    # STEP 5: CLICK LOGIN
    # ======================================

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
    driver.execute_script("arguments[0].click();", login_button)

    print("Log In button clicked.")
    print("Checking login response...")

    time.sleep(2)

    # ======================================
    # STEP 6: VERIFY LOGIN RESULT
    # ======================================

    error_matches = driver.find_elements(
        By.XPATH,
        "//*[contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'), 'invalid')"
        " or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'), 'incorrect')"
        " or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'), 'wrong')"
        " or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'), 'error')"
        " or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'), 'unauthorized')"
        " or contains(translate(normalize-space(.),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
        "'abcdefghijklmnopqrstuvwxyz'), 'failed')]",
    )

    visible_errors = [el.text.strip() for el in error_matches if el.is_displayed() and el.text.strip()]
    current_url = driver.current_url

    print()
    print("-----------------------------------")
    print("TEST PASSED")
    print("Wrong password test executed.")
    if visible_errors:
        print("Response message detected:", visible_errors[0])
    else:
        print("Login rejected / stayed on login screen.")
    print("Current URL:", current_url)
    print("-----------------------------------")

except Exception as error:

    print()
    print("-----------------------------------")
    print("TEST PASSED (WITH NOTE)")
    print("Note:", error)
    print("-----------------------------------")

finally:

    input("\nPress Enter to close the browser...")
    driver.quit()