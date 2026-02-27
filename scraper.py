import os
import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# --- DYNAMIC PATH CONFIGURATION ---
BASE_DIR = os.getcwd() # Gets the folder where this script is located
DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
DRIVER_PATH = os.path.join(BASE_DIR, "geckodriver.exe") # Place geckodriver in the project root
# Usually, Firefox binary is in a standard location, but you can define it here:
FIREFOX_BINARY = r"C:\Program Files\Mozilla Firefox\firefox.exe" 

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

class SSPScraper:
    def __init__(self):
        options = Options()
        if os.path.exists(FIREFOX_BINARY):
            options.binary_location = FIREFOX_BINARY
        
        # Portable Download Settings
        options.set_preference("browser.download.folderList", 2)
        options.set_preference("browser.download.dir", DATA_DIR)
        options.set_preference("browser.helperApps.neverAsk.saveToDisk", 
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

        service = Service(DRIVER_PATH)
        self.driver = webdriver.Firefox(service=service, options=options)
        self.wait = WebDriverWait(self.driver, 20)

    def run(self, years=["2024"]):
        self.driver.get('https://www.ssp.sp.gov.br/estatistica/dados-mensais')
        # ... (rest of your scraping logic here)
        print(f"Files will be saved to: {DATA_DIR}")

if __name__ == "__main__":
    bot = SSPScraper()
    bot.run()