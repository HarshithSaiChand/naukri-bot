import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'naukri_bot'))

import time
import csv
from datetime import datetime
from config.naukri_secrets import username, password, headless, browser_profile_path
from config.naukri_search import keywords, location, experience, daily_apply_limit
from modules.naukri_browser import init_driver
from modules.naukri_scraper import NaukriScraper
from modules.naukri_applier import NaukriApplier

def main():
    driver = init_driver(headless=headless, profile_path=browser_profile_path)
    scraper = NaukriScraper(driver)
    applier = NaukriApplier(driver)

    try:
        # Step 1: Login (Manual first for simplicity, then automated)
        driver.get("https://www.naukri.com/nlogin/login")
        print("Please ensure you are logged in. Waiting 30 seconds for manual check...")
        time.sleep(30) # Allow time for manual login if not using profile

        # Step 2: Search Jobs
        scraper.search_jobs(keywords, location, experience)

        # Step 3: Iterate and Apply
        jobs_applied = 0
        job_cards = scraper.get_job_cards()
        print(f"Found {len(job_cards)} jobs on this page.")

        for card in job_cards:
            if jobs_applied >= daily_apply_limit:
                print("Daily limit reached.")
                break

            details = scraper.extract_job_details(card)
            if details:
                print(f"Applying to: {details['title']} at {details['company']}")
                applier.apply(details['link'])
                jobs_applied += 1
                
                # Log to CSV
                with open('naukri_applied_jobs.csv', 'a', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow([details['title'], details['company'], details['link'], datetime.now()])
                
                time.sleep(5) # Cooldown

    except Exception as e:
        print(f"Main loop error: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
