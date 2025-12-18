import requests
from bs4 import BeautifulSoup

# 1. Write a Python program to retrieve all the
# paragraph tags from an html page.

site = 'https://www.msn.com/en-us/travel/article/i-m-a-teacher-and-i-see-this-too-often-people-are-sharing-the-toxic-trends-they-re-already-noticing-with-gen-a/ar-AA1vxN4r?rc=1'
page = requests.get(site)
soup = BeautifulSoup(page.content, 'html.parser')

# allPTags = soup.findAll('p')
allH3SubHeadings = soup.select('h3.article-sub-heading')
# print("Found {} p-tags at {}".format(len(allPTags), site))
print("Found {} h3-tags at {}".format(len(allH3SubHeadings), site))
print("-----------------------------------------------------")
# for pTag in allPTags:
#     print(pTag)

for h3Heading in allH3SubHeadings:
    print(h3Heading)


# 2. Write a Python program to extract all the 
# URLs from the webpage python.org that are nested 
# within <li> tags from. 
# Hint: Import requests as well, this is best used in a for block.

# site = 'http://python.org/'
# page = requests.get(site)
# soup = BeautifulSoup(page.content, 'html.parser')

# elms = soup.select('li [href]')
# print("\nFound {} URLs at {}".format(len(elms), site))
# print("----------------------------------------------------")
# for anchor in elms:
#     print(anchor.get('href'))

# 3. Write a Python program to find all the h2 tags
# and list the first four from the webpage python.org.

# h2Tags = soup.select('h2')
# print("\nFound {} h2-tags at {}".format(len(h2Tags), site))
# print("-----------------------------------------------------")
# for i in range(4):
#     print(h2Tags[i])