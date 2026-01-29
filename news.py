from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from datetime import datetime
import os
import sys

if getattr(sys, 'frozen', False):
    app_path = os.path.dirname(sys.executable)
else:
    app_path = os.path.dirname(os.path.abspath(__file__))


now = datetime.now()
mdy = f"{now.month:02d}{now.year}"

website='https://www.thesun.co.uk/sport/football/'

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get(website)

containers = driver.find_elements(by="xpath", value='//div[@class="story__copy-container"]')


titles=[]
subtitles=[]
links=[]


 
for container in containers:
    title=container.find_element(by="xpath",value='./a/p').text
    subtitle=container.find_element(by="xpath",value='./a/h3').text
    link=container.find_element(by="xpath",value='./a').get_attribute("href")
    titles.append(title)
    subtitles.append(subtitle)
    links.append(link)



my_dict={'title': titles, 'subtitle': subtitles, 'link': links}
df_headlines=pd.DataFrame(my_dict)
file_name=f'headline--{mdy}.csv'
final_path=os.path.join(app_path,file_name)
df_headlines.to_csv(final_path)

driver.quit()
