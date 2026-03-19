# type: ignore
import pandas as pd
from scraper.Leuven import ImmoElizaScraping

def main():
    scraper = ImmoElizaScraping()

    all_data = scraper.scrape_by_provencies()
    unique_data = scraper.remove_duplicates(all_data)
    scraper.save_to_csv()
    cleaned_df = scraper.clean_csv_file()

if __name__ == "__main__": 
    main()