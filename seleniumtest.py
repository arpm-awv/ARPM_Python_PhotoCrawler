from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

site = "https://www.msn.com/en-us/travel/article/i-m-a-teacher-and-i-see-this-too-often-people-are-sharing-the-toxic-trends-they-re-already-noticing-with-gen-a/ar-AA1vxN4r?rc=1"

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

driver.get(site)

# Find the Shadow Root element
sr1 = driver.find_element(By.CSS_SELECTOR, "fluent-design-system-provider") #.shadow_root
# sr1 = sh1.shadow_root #driver.execute_script('return arguments[0].shadowRoot', sh1)

sr2 = sr1.find_element(By.CSS_SELECTOR, "fluent-design-system-provider") #.shadow_root
# sr2 = sh2.shadow_root #driver.execute_script('return arguments[0].shadowRoot', sh2)

sr3 = sr2.find_element(By.CSS_SELECTOR, "cp-element").shadow_root
# sr3 = sh3.shadow_root

# Parse the Shadow Root content with BeautifulSoup
soup = BeautifulSoup(sr3.get_attribute("innerHTML"), "html.parser")

# Extract data from the Shadow Root
# ...
allH3SubHeadings = soup.select('h3.article-sub-heading')

print("Found {} h3-tags at {}".format(len(allH3SubHeadings), site))
print("-----------------------------------------------------")

for h3Heading in allH3SubHeadings:
    print(h3Heading)

driver.quit()