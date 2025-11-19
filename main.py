from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.by import By

from selenium.webdriver.common.by import By
import requests
from argparse import ArgumentParser
from bs4 import BeautifulSoup
import os


def download_images(url, save_directory="downloaded_images"):
    if not os.path.exists(save_directory):
        os.makedirs(save_directory)

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    img_tags = soup.find_all("img")

    for img in img_tags:
        img_url = img.get("src")
        if not img_url:
            continue

        # Handle relative URLs
        if not img_url.startswith("http"):
            img_url = requests.compat.urljoin(url, img_url)

        try:
            img_data = requests.get(img_url).content
            img_name = os.path.basename(
                img_url.split("?")[0]
            )  # Remove query parameters
            with open(os.path.join(save_directory, img_name), "wb") as f:
                f.write(img_data)
            print(f"Downloaded: {img_name}")
        except requests.exceptions.RequestException as e:
            print(f"Error downloading image {img_url}: {e}")


# Example usage:
# website_url = "https://example.com"
# download_images(website_url)


def launch_webdriver(url):
    print(f"Navigating to URL: {url}")
    #
    # options = FirefoxOptions()
    # options.binary_location = r"/usr/bin/firefox"
    # # options.add_argument("-headless")
    #
    # gecko_path = os.environ["GECKODRIVER_PATH"]
    # print("Using geckodriver at:", gecko_path)
    # service = FirefoxService(gecko_path)
    # driver = webdriver.Firefox(service=service, options=options)
    driver = webdriver.Chrome()
    driver.get(url)
    # heading = driver.find_element(By.CSS_SELECTOR, "#bx_3218110189_13 > p")
    # print(heading.text)


def main():
    print("Hello from scrapit!")
    parser = ArgumentParser()
    parser.add_argument(
        "-u", "--url", help="Website URL to scrap images from", type=str
    )
    args = parser.parse_args()

    launch_webdriver(args.url)
    # download_images(args.url)


if __name__ == "__main__":
    main()
