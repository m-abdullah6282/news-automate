from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

website='https://www.thesun.co.uk/sport/football/'

service = Service(ChromeDriverManager().install())
driver=webdriver.Chrome()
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


my_dict={'title':titles,'subtitle' :subtitle,'link':links}
df_headlines=pd.DataFrame(my_dict)
df_headlines.to_csv('headlines.csv')

driver.quit()