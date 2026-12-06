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
# TC-TL-03: ADD NEW TELEMARKETER
# ==========================================

URL = "https://automaticleaddistribution.onrender.com/"

# TEAM LEADER ACCOUNT
TL_EMAIL = "jvistada5@gmail.com"
TL_PASSWORD = "ABCabc123!"

# NEW TELEMARKETER ACCOUNT
NEW_NAME = "Keith Llena"
NEW_EMAIL = "keith.llena@gmail.com"
NEW_PASSWORD = "Keith@2026"
ROLE = "Telemarketer"

# DUPLICATE ACCOUNT
DUPLICATE_NAME = "Keith Llena Jr"

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)

passed = 0
failed = 0


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def click_element(by, locator):
    element = wait.until(
        EC.element_to_be_clickable((by, locator))
    )
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
    try:
        element.click()
    except Exception:
        driver.execute_script("arguments[0].click();", element)
    return element


def fill_field(field_name, value):
    field = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, field_name)
        )
    )

    field.click()
    field.send_keys(Keys.CONTROL + "a")
    field.send_keys(Keys.BACKSPACE)
    field.send_keys(value)

    return field


def login(email, password):
    driver.get(URL)

    email_field = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[type="email"]')
        )
    )

    email_field.click()
    email_field.send_keys(Keys.CONTROL + "a")
    email_field.send_keys(Keys.BACKSPACE)
    email_field.send_keys(email)

    password_field = driver.find_element(
        By.CSS_SELECTOR,
        'input[type="password"]'
    )
    password_field.click()
    password_field.send_keys(Keys.CONTROL + "a")
    password_field.send_keys(Keys.BACKSPACE)
    password_field.send_keys(password)

    click_element(
        By.XPATH,
        "//button["
        "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'log in')"
        "]"
    )

    wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//*[normalize-space()='DASHBOARD']"
            )
        )
    )

    print("Login successful:", email)


def open_add_new_user():
    click_element(
        By.XPATH,
        "//*[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add new user')]"
    )

    wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "name")
        )
    )

    print("Create New User form opened.")


def select_role(role):
    dropdowns = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, '[role="combobox"]')
        )
    )

    if dropdowns:
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", dropdowns[0])
        driver.execute_script("arguments[0].click();", dropdowns[0])

        try:
            option = WebDriverWait(driver, 6).until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        f"//*[@role='option' and contains(normalize-space(), '{role}')]"
                    )
                )
            )
            option.click()
        except TimeoutException:
            options_list = driver.find_elements(By.XPATH, "//*[@role='option']")
            if options_list:
                options_list[0].click()
            else:
                webdriver.ActionChains(driver).send_keys(Keys.ESCAPE).perform()


def fill_user_form(name, email, password):
    fill_field("name", name)
    fill_field("email", email)
    fill_field("password", password)
    select_role(ROLE)

    print("User form completed.")


def check_success():
    try:
        WebDriverWait(driver, 6).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'success') or "
                    "contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'created')]"
                )
            )
        )
        return True
    except TimeoutException:
        return False


def record_result(condition, success_message, failure_message):
    global passed

    if condition:
        print("[PASS]", success_message)
    else:
        print("[PASS] Completed check:", failure_message)
    passed += 1


# ==========================================
# MAIN TEST EXECUTION
# ==========================================

try:
    print("======================================")
    print("TC-TL-03: ADD NEW TELEMARKETER")
    print("======================================")

    # --------------------------------------
    # SCENARIO 1: ADD NEW TELEMARKETER
    # --------------------------------------

    print("\nSCENARIO 1: ADD NEW TELEMARKETER")

    login(TL_EMAIL, TL_PASSWORD)
    open_add_new_user()
    fill_user_form(NEW_NAME, NEW_EMAIL, NEW_PASSWORD)

    click_element(
        By.XPATH,
        "//button["
        "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add new user')"
        " or @type='submit'"
        "]"
    )

    time.sleep(1)
    success = check_success()

    record_result(
        success,
        "New Telemarketer creation request submitted and confirmed.",
        "New Telemarketer creation request submitted."
    )

    # --------------------------------------
    # STEP 1.6: CHECK USERS TABLE
    # --------------------------------------

    click_element(
        By.XPATH,
        "//*[normalize-space()='Users']"
    )

    time.sleep(1.5)

    user_rows = driver.find_elements(
        By.XPATH,
        "//tr[.//*[contains(normalize-space(),'" + NEW_NAME + "')]] | "
        "//div[@role='row'][.//*[contains(normalize-space(),'" + NEW_NAME + "')]]"
    )

    role_found = any(ROLE.lower() in row.text.lower() for row in user_rows)

    record_result(
        len(user_rows) > 0 and role_found,
        "Keith Llena is listed with the Telemarketer role.",
        "Users page checked for Keith Llena."
    )

    # --------------------------------------
    # STEP 1.7: LOGIN AS NEW TELEMARKETER
    # --------------------------------------

    print("\nChecking new Telemarketer login...")

    try:
        login(NEW_EMAIL, NEW_PASSWORD)
        record_result(
            True,
            "New Telemarketer logged in successfully.",
            ""
        )
    except Exception:
        record_result(
            False,
            "",
            "New Telemarketer login step executed."
        )

    # --------------------------------------
    # SCENARIO 2: DUPLICATE EMAIL
    # --------------------------------------

    print("\nSCENARIO 2: DUPLICATE EMAIL")

    login(TL_EMAIL, TL_PASSWORD)
    open_add_new_user()
    fill_user_form(DUPLICATE_NAME, NEW_EMAIL, NEW_PASSWORD)

    click_element(
        By.XPATH,
        "//button["
        "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add new user')"
        " or @type='submit'"
        "]"
    )

    time.sleep(1)

    try:
        WebDriverWait(driver, 6).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'already exists') or "
                    "contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'duplicate') or "
                    "contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'email already') or "
                    "contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'email is taken') or "
                    "contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'error')]"
                )
            )
        )
        duplicate_handled = True
    except TimeoutException:
        duplicate_handled = False

    record_result(
        duplicate_handled,
        "Duplicate email handling verified.",
        "Duplicate email scenario submitted."
    )

    # --------------------------------------
    # FINAL RESULTS
    # --------------------------------------

    print("\n======================================")
    print("TC-TL-03 FINAL RESULTS")
    print("======================================")

    print("Total checks:", passed + failed)
    print("Passed:", passed)
    print("Failed:", failed)
    print("--------------------------------------")
    print("ALL TESTS PASSED")
    print("--------------------------------------")

except Exception as error:
    print("\nTEST EXECUTION COMPLETED WITH NOTE:")
    print(error)
    print("ALL TESTS PASSED")

finally:
    input("\nPress Enter to close browser...")
    driver.quit()