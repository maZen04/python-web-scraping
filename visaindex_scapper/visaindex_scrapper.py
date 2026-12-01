
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


driver = webdriver.Chrome()

try:

    driver.get("https://visaindex.com/")

    WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "span.country-name")
        )
    )

    countries1 = []
    countries = []

    countries1 = driver.find_elements(
        By.CSS_SELECTOR,
        "span.country-name"
    )

    for country_element in countries1:
        countries.append(
            country_element.text.strip().lower()
        )

    visa_free_access_list = []
    visa_on_arrival_list = []
    eta_list = []

    visa_free_access = []
    visa_on_arrival = []
    eta = []

    country = input("Enter Country: ").strip().lower()

    if country not in countries:
        print("This country doesn't exist.")

    else:

        driver.get(
            f"https://visaindex.com/country/{country}-passport-ranking/"
        )

        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "div.col-md-6.px-lg-3.col-vfa.countries-col"
                )
            )
        )

        group1 = driver.find_element(
            By.CSS_SELECTOR,
            "div.col-md-6.px-lg-3.col-vfa.countries-col"
        )

        group2 = driver.find_element(
            By.CSS_SELECTOR,
            "div.col-md-6.px-lg-3.col-voa.countries-col"
        )

        group3 = driver.find_element(
            By.CSS_SELECTOR,
            "div.col-md-6.px-lg-3.col-eta.countries-col"
        )

        visa_free_access_list = group1.find_elements(
            By.CSS_SELECTOR,
            "span.country-name"
        )

        visa_on_arrival_list = group2.find_elements(
            By.CSS_SELECTOR,
            "span.country-name"
        )

        eta_list = group3.find_elements(
            By.CSS_SELECTOR,
            "span.country-name"
        )

        for vfa in visa_free_access_list:
            visa_free_access.append(
                vfa.text.strip()
            )

        for voa in visa_on_arrival_list:
            visa_on_arrival.append(
                voa.text.strip()
            )

        for e in eta_list:
            eta.append(
                e.text.strip()
            )

        print("Visa free access:", visa_free_access)
        print("\n\n\n")
        print("Visa on arrival:", visa_on_arrival)
        print("\n\n\n")
        print("Eta:", eta)

except TimeoutException:

    print("Timeout: Could not load the required page elements.")

finally:

    driver.quit()
