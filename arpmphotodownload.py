from bs4 import BeautifulSoup
import requests
import urllib.request
from PIL import Image
from pathlib import Path
import os

# sites = [ "https://www.arpm.com/rentals/student/","https://www.arpm.com/rentals/student/page/2/","https://www.arpm.com/rentals/student/page/3/","https://www.arpm.com/rentals/student/page/4/","https://www.arpm.com/rentals/student/page/5/","https://www.arpm.com/rentals/student/page/6/","https://www.arpm.com/rentals/student/page/7/" ]

# Professional sites
sites = [ "https://www.arpm.com/rentals/professional/","https://www.arpm.com/rentals/professional/page/2/","https://www.arpm.com/rentals/professional/page/3/","https://www.arpm.com/rentals/professional/page/4/","https://www.arpm.com/rentals/professional/page/5/","https://www.arpm.com/rentals/professional/page/6/","https://www.arpm.com/rentals/professional/page/7/",
         "https://www.arpm.com/rentals/professional/page/8/","https://www.arpm.com/rentals/professional/page/9/","https://www.arpm.com/rentals/professional/page/10/","https://www.arpm.com/rentals/professional/page/11/","https://www.arpm.com/rentals/professional/page/12/","https://www.arpm.com/rentals/professional/page/13/","https://www.arpm.com/rentals/professional/page/14/","https://www.arpm.com/rentals/professional/page/15/" ]

uagent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36'
headers = { 'User-Agent': uagent}

for site in sites:
    try:
        response = requests.get(site, headers = headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        exit()


    soup = BeautifulSoup(response.text, "html.parser")

    properties = soup.find_all(attrs={"class": "property-listing"})

    for p in properties:
        a = p.find('a')
        page = a.get('href')

        try:
            response = requests.get(page, headers=headers)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error getting the page: {e}")
            continue

        pagesoup = BeautifulSoup(response.text, "html.parser")

        list = pagesoup.find(attrs={"class": "slides"})

        items = list.find_all('li')

        for item in items:
            a = item.find('a')
            image = a.get('href')

            file = Path(Path(image).name).name

            print(file)
            current_dir = os.getcwd()
            
            opener = urllib.request.build_opener()
            opener.addheaders = [('User-Agent', uagent)]

            try:
                urllib.request.install_opener(opener)
                urllib.request.urlretrieve(image,f"{current_dir}\\prophotos\\{file}")
            except Exception as e:
                print(f"An error occurred: {e}")
                continue

