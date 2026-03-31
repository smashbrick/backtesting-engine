import yfinance as yf
import pandas as pd
import os

class DataHandler:

    def download(self, tick, start, end):
        #Download data first, using yFinance here
        data = yf.download(tick, start=start, end=end)

        #Store data for now in csv file? Move to bottom after all the tests
        data.to_csv(f"data/{tick}.csv")

        # Ensure that no empty file is downloaded





a = DataHandler()

a.download("AAPL", start="2023-01-01", end="2024-01-01")

    
# Ensure that there are no duplicates
# Ensure that there are no empty column or rows
# Ensure there's no redunant or duplicate data for same ticker



