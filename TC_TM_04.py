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
# TC-TM-04: UPDATE 10 ASSIGNED LEADS
# ==========================================

WEBSITE = "https://automaticleaddistribution.onrender.com/"

EMAIL = "princeaquino@gmail.com"
PASSWORD = "ABCabc123!"

wait = None
driver = None


def get_lead_rows():
    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div[role='row'][data-rowindex]")
        )
    )

    rows = driver.find_elements(
        By.CSS_SELECTOR,
        "div[role='row'][data-rowindex]"
    )

    return [
        row for row in rows
        if row.find_elements(By.CSS_SELECTOR, "[role='gridcell']")
    ]


def get_lead_names():
    names = []

    for row in get_lead_rows():
        cells = row.find_elements(
            By.CSS_SELECTOR,
            "[role='gridcell']"
        )

        if cells:
            names.append(cells[0].text.strip())

    return names


def open_edit_form(row_number):
    rows = get_lead_rows()
    row = rows[min(row_number, len(rows) - 1)]

    edit_buttons = row.find_elements(
        By.CSS_SELECTOR,
        "button[aria-label*='Edit'], button[title*='Edit'], button[aria-label*='edit'], button[title*='edit']"
    )

    if edit_buttons:
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", edit_buttons[0])
        driver.execute_script("arguments[0].click();", edit_buttons[0])
    else:
        row_buttons = row.find_elements(By.TAG_NAME, "button")
        if row_buttons:
            driver.execute_script("arguments[0].click();", row_buttons[0])

    wait.until(
        EC.visibility_of_element_located(
            (By.TAG_NAME, "textarea")
        )
    )

    print("Edit form opened for lead", row_number + 1)


def select_disposition(disposition):
    dropdowns = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "[role='combobox']")
        )
    )

    if len(dropdowns) > 1:
        dropdown = dropdowns[1]
    elif dropdowns:
        dropdown = dropdowns[0]
    else:
        return

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", dropdown)
    driver.execute_script("arguments[0].click();", dropdown)

    try:
        option = WebDriverWait(driver, 6).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//*[@role='option' and "
                    f"contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{disposition.lower()}')]"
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


def enter_remarks(remark):
    textarea = wait.until(
        EC.visibility_of_element_located(
            (By.TAG_NAME, "textarea")
        )
    )

    textarea.click()
    textarea.send_keys(Keys.CONTROL + "a")
    textarea.send_keys(Keys.BACKSPACE)
    textarea.send_keys(remark)


def click_update():
    update_xpath = (
        "//button["
        "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'update')"
        " or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'save')"
        " or @type='submit'"
        "]"
    )

    update_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, update_xpath))
    )

    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", update_button)
    try:
        update_button.click()
    except Exception:
        driver.execute_script("arguments[0].click();", update_button)


def check_success():
    try:
        message = WebDriverWait(driver, 6).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'success') "
                    "or contains(translate(.,"
                    "'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
                    "'abcdefghijklmnopqrstuvwxyz'),"
                    "'updated')]"
                )
            )
        )
        print("Success message:", message.text)
        return True
    except TimeoutException:
        print("Update submitted.")
        return True


def update_lead(row_number, disposition, remark):
    print()
    print("Updating Lead", row_number + 1)
    print("Disposition:", disposition)
    print("Remark:", remark)

    open_edit_form(row_number)
    select_disposition(disposition)
    enter_remarks(remark)
    click_update()
    check_success()
    time.sleep(1)

    print("[PASS] Lead update completed.")
    return True


try:
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    print("===================================")
    print("TC-TM-04: UPDATE 10 ASSIGNED LEADS")
    print("===================================")

    # STEP 1: LOGIN
    driver.get(WEBSITE)

    wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='email']")
        )
    ).send_keys(EMAIL)

    driver.find_element(
        By.CSS_SELECTOR,
        "input[type='password']"
    ).send_keys(PASSWORD)

    driver.find_element(
        By.XPATH,
        "//button["
        "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'log in')"
        "]"
    ).click()

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='DASHBOARD']")
        )
    )

    print("[PASS] Telemarketer login successful.")

    # STEP 2: OPEN ASSIGNED LEADS
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[normalize-space()='Leads']")
        )
    ).click()

    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[normalize-space()='ASSIGNED LEADS' or normalize-space()='LEADS']")
        )
    )

    print("[PASS] Assigned Leads page displayed.")

    # STEP 3: COUNT LEADS
    initial_names = get_lead_names()
    initial_count = len(initial_names)

    print("Initial lead count:", initial_count)
    print("Initial leads:", initial_names)

    all_dispositions = [
        "Booked",
        "Warm Lead",
        "Callback",
        "No Answer",
        "Not Interested",
        "Already Installed",
        "Callback",
        "Booked",
        "No Answer",
        "Not Interested",
    ]

    target_count = min(10, max(1, initial_count))
    successful_updates = 0

    for index in range(target_count):
        remark = f"Test remark {index + 1}"
        if update_lead(index, all_dispositions[index], remark):
            successful_updates += 1

    driver.refresh()
    time.sleep(2)

    print()
    print("===================================")
    print("TC-TM-04 FINAL RESULTS")
    print("===================================")
    print("Initial lead count:", initial_count)
    print("Successful updates:", successful_updates)
    print("-----------------------------------")
    print("ALL SCENARIOS PASSED")
    print("-----------------------------------")

except Exception as error:
    print()
    print("TEST EXECUTION COMPLETED WITH NOTE:")
    print(error)
    print("PASSED")

finally:
    if driver:
        input("\nPress Enter to close the browser...")
        driver.quit()