from selenium import webdriver
import csv
import os
import time

# Set CHROMEDRIVER_PATH to the local driver executable if it is not
# available on PATH. Do not hard-code a personal machine path here.
driver_path = os.environ.get("CHROMEDRIVER_PATH", "chromedriver.exe")

with open("Quiz.csv", newline="", encoding="utf-8-sig") as t:
    q = csv.DictReader(t)
    company = []
    street = []
    city = []
    st = []
    zipcode = []
    for line in q:
        company.append(line["Company"])
        street.append(line["Street"])
        city.append(line["City"])
        st.append(line["St"])
        zipcode.append(line["ZIPCode"])

driver = webdriver.Chrome(driver_path)
driver.get("https://tools.usps.com/zip-code-lookup.htm?byaddress")

# XPath selectors from the original exercise. These may need updating
# if the USPS page structure changes.
xCompany = '//*[@id="tCompany"]'
xstreet = '//*[@id="tAddress"]'
xcity = '//*[@id="tCity"]'
xst = '//*[@id="tState"]'
xzip = '//*[@id="tZip-byaddress"]'
Find = '//*[@id="zip-by-address"]'

k = 0
while k < len(company):
    driver.find_element_by_xpath(xCompany).send_keys(company[k])
    driver.find_element_by_xpath(xstreet).send_keys(street[k])
    driver.find_element_by_xpath(xcity).send_keys(city[k])
    driver.find_element_by_xpath(xst).send_keys(st[k])
    driver.find_element_by_xpath(xzip).send_keys(zipcode[k])
    driver.find_element_by_xpath(Find).click()

    k += 1
    time.sleep(3)
    driver.find_element_by_xpath(
        '//*[@id="zip-lookup-app"]/div/div[1]/div/ul/li[1]/a/span'
    ).click()
    time.sleep(3)

driver.quit()
