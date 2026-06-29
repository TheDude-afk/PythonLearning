import json
from selenium import webdriver
import time
from bs4 import BeautifulSoup
url = "https://archive.ics.uci.edu/dataset/53/iris"



driver = webdriver.Chrome()
# driver.implicitly_wait(10)
driver.get(url)
soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()




tables = soup.find("table")

scraped_data = []
a = [str(sus.text).strip() for sus in tables.find("tr").find_all("th")]

all_rows = tables.find_all("tr")

for row in all_rows:
    cells = row.find_all("td")
    
    if cells:
        data = [str(cell.text).strip() for cell in cells]
        print(data)
        row_dict = dict(zip(a, data))
        scraped_data = scraped_data + [row_dict]

with open("extracted.json", "w", encoding = "utf-8") as f:
    json.dump(scraped_data, f, indent=4)


print("successfully saved data to iris_variables.json!")
