# import required packages
from selenium import webdriver
from selenium.webdriver.common.by import By
import json

# define a function to get the review URLs
options = webdriver.ChromeOptions()
# options.add_argument("--headless=new")


# define a function to get the review URLs from Google maps
def getUrls():
    search = input('Enter business name and location')
    forUrl = search.replace(' ', '+')
    browser = webdriver.Chrome(options=options)
    browser.get(f"https://www.google.com/maps/search/{forUrl}")

    results = browser.find_element(By.XPATH, f'//div[@aria-label="Results for {search}"]')
    anchorTags = results.find_elements(By.XPATH, "//a[@class='hfpxzc']")

    linkCount = len(anchorTags)
    for linkCount in range(10):
        browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", results)
        anchorTags = results.find_elements(By.XPATH, "//a[@class='hfpxzc']")
        linkCount = len(anchorTags)

    urls = []

    for tag in anchorTags:
        urls.append(tag.get_attribute('href'))
    browser.quit()
    return urls


# define a function that extracts reviews from the collected URLs
def extractReviews(urls):
    all_reviews = []
    for url in urls[:2]:
        try:
            browser = webdriver.Chrome(options=options)
            browser.get(url)
            browser.find_element(By.XPATH, '//div[contains(text(),"Reviews")]').click()

            reviewArea = browser.find_element(By.XPATH, '//div[@class="m6QErb DxyBCb kA9KIf dS8AEf XiKgde "]')
            browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", reviewArea)

            place = url.split('/')[5]
            place = " ".join(place.split('+'))
            reviews = browser.find_element(By.XPATH, f'//div[@aria-label="{place}"]')
            reviewDivs = browser.find_elements(By.XPATH, "//div[@class='jftiEf fontBodyMedium ']")

            count = len(reviewDivs)
            for count in range(10):
                browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", reviews)
                reviewDivs = browser.find_elements(By.XPATH, "//div[@class='jftiEf fontBodyMedium ']")

            for review in reviewDivs:
                all_reviews.append(
                    {
                        "Reviewer": review.find_element(By.CLASS_NAME, 'd4r55 ').text,
                        "About": review.find_element(By.CLASS_NAME, 'RfnDt ').text,
                        "Rating": review.find_element(By.CLASS_NAME, 'kvMYJc').get_attribute('aria-label'),
                        "Reviewed On": review.find_element(By.CLASS_NAME, 'rsqaWe').text,
                        "Review Text": review.find_element(By.CLASS_NAME, 'MyEned').text

                    }
                )
            browser.quit()
            print(len(all_reviews))
        except:
            continue
    return all_reviews


# integrated the defined functions
if __name__ == "__main__":
    # call getUrls() to get the URLs form map
    urls = getUrls()

    # call extractReviews() to extract reviews from the collected URLs
    data = extractReviews(urls)

    # write the extracted reviews
    with open("googleReviews.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)