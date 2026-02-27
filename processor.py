import os
import glob
import pandas as pd

# --- DYNAMIC PATH CONFIGURATION ---
BASE_DIR = os.getcwd()
INPUT_DIR = os.path.join(BASE_DIR, "data", "raw")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
FINAL_FILE = os.path.join(OUTPUT_DIR, "panel_data_crime_sp.xlsx")

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

def process_all():
    files = glob.glob(os.path.join(INPUT_DIR, "*.xlsx"))
    if not files:
        print(f"No files found in {INPUT_DIR}. Run the scraper first!")
        return
    
    # ... (Your pandas logic to merge files)
    print(f"Processing {len(files)} files...")
    # df_final.to_excel(FINAL_FILE)

if __name__ == "__main__":
    process_all()