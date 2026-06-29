import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

class NaukriScraper:
    def __init__(self, driver):
        self.driver = driver

    def search_jobs(self, keywords, location, experience):
        # Format the URL for Naukri search
        # Example: https://www.naukri.com/software-engineer-jobs-in-bangalore?experience=0
        query = "-".join(keywords[0].lower().split())
        loc = "-".join(location.lower().split())
        url = f"https://www.naukri.com/{query}-jobs-in-{loc}?experience={experience}"
        
        print(f"Navigating to: {url}")
        self.driver.get(url)
        time.sleep(5) # Wait for page to load

    def get_job_cards(self):
        # updated selector: .srp-jobtuple-wrapper
        # Fallback to broad selector if needed
        cards = self.driver.find_elements(By.CLASS_NAME, "srp-jobtuple-wrapper")
        if not cards:
            cards = self.driver.find_elements(By.CSS_SELECTOR, "div.srp-job-tuple") # Old selector as fallback
        return cards

    def extract_job_details(self, card):
        try:
            # Updated selectors based on research
            title_ele = card.find_element(By.CSS_SELECTOR, "a.title")
            title = title_ele.text
            link = title_ele.get_attribute("href")
            
            try:
                company = card.find_element(By.CSS_SELECTOR, "a.comp-name").text
            except NoSuchElementException:
                company = "Unknown Company"
                
            return {
                "title": title,
                "link": link,
                "company": company
            }
        except NoSuchElementException as e:
            print(f"Error extracting details from card: {e}")
            return None
