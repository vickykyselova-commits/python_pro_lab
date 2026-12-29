from logging import *
from datetime import date
basicConfig(level=DEBUG, filename="logging.txt", filemode="w", encoding="utf-8",
format="Date:%(asctime)s :%(levelname)s - %(message)s")
# "w", "r", "a"
today = date.today().strftime("%Y-%m-%d")
info(f"Сьогодні {today}")