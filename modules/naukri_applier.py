import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class NaukriApplier:
    def __init__(self, driver):
        self.driver = driver

    def apply(self, job_link):
        self.driver.execute_script(f"window.open('{job_link}', '_blank');")
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)

        try:
            # Look for Apply button
            # Common selectors for Naukri apply buttons
            apply_button_selectors = [
                (By.ID, "apply-button"),
                (By.CLASS_NAME, "apply-button"),
                (By.XPATH, "//button[contains(text(), 'Apply')]"),
                (By.XPATH, "//button[contains(text(), 'Apply on company site')]")
            ]

            apply_btn = None
            for by, val in apply_button_selectors:
                try:
                    apply_btn = self.driver.find_element(by, val)
                    if apply_btn.is_displayed():
                        break
                except NoSuchElementException:
                    continue

            if apply_btn:
                if "Apply on company site" in apply_btn.text:
                    print(f"External job detected: {job_link}")
                    # Log as external and close
                else:
                    apply_btn.click()
                    print(f"Successfully clicked apply for: {job_link}")
                    time.sleep(2)
                    # Handle post-apply popups if any
            else:
                print(f"Apply button not found for: {job_link}")

        except Exception as e:
            print(f"Error applying to {job_link}: {e}")
        finally:
            self.driver.close()
            self.driver.switch_to.window(self.driver.window_handles[0])
