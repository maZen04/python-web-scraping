
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import csv
import os


BASE_URL = "https://www.yallakora.com/matches-center"


def get_page(driver, date):

    url = f"{BASE_URL}?date={date}#days"

    driver.get(url)

    print("URL:", driver.current_url)
    print("Title:", driver.title)

    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.matchCard")
            )
        )

        print("Page loaded successfully.")

    except TimeoutException:

        print("Timeout: Championship elements not found.")

    return driver


def find_championships(driver):

    selectors = [
        "div.matchCard",
        ".matchCard",
        "div[class*='matchCard']"
    ]

    for selector in selectors:

        championships = driver.find_elements(
            By.CSS_SELECTOR,
            selector
        )

        if championships:
            print("Selector used:", selector)
            return championships

    return []


def get_championship_title(championship):

    titles = championship.find_elements(
        By.TAG_NAME,
        "h2"
    )

    if titles:
        return titles[0].text.strip()

    return "Unknown Championship"


def get_matches(championship):

    matches = championship.find_elements(
        By.CSS_SELECTOR,
        "div.item"
    )

    if not matches:
        matches = championship.find_elements(
            By.CSS_SELECTOR,
            ".item"
        )

    return matches


def get_team_name(match, class_name):

    teams = match.find_elements(
        By.CSS_SELECTOR,
        f".{class_name}"
    )

    if teams:
        return teams[0].text.strip()

    return "Unknown"


def get_score(match):

    score_elements = match.find_elements(
        By.CSS_SELECTOR,
        ".MResult .score"
    )

    if len(score_elements) >= 2:

        team_a_score = score_elements[0].text.strip()
        team_b_score = score_elements[1].text.strip()

        return f"{team_a_score} - {team_b_score}"

    return "Unknown"


def get_match_time(match):

    time_elements = match.find_elements(
        By.CSS_SELECTOR,
        ".time"
    )

    if time_elements:
        return time_elements[0].text.strip()

    return "Unknown"


def extract_match_data(championships):

    matches_details = []

    for championship in championships:

        championship_title = get_championship_title(
            championship
        )

        print("\nChampionship:", championship_title)

        all_matches = get_matches(championship)

        print("Matches found:", len(all_matches))

        for match in all_matches:

            team_a = get_team_name(
                match,
                "teamA"
            )

            team_b = get_team_name(
                match,
                "teamB"
            )

            score = get_score(match)

            match_time = get_match_time(match)

            print()
            print("Championship:", championship_title)
            print("Team A:", team_a)
            print("Score:", score)
            print("Team B:", team_b)
            print("Time:", match_time)
            print("=" * 50)

            matches_details.append({
                "نوع البطولة": championship_title,
                "الفريق الاول": team_a,
                "النتيجة": score,
                "الفريق الثاني": team_b,
                "الوقت": match_time
            })

    return matches_details


def save_to_csv(matches_details, date):

    if not matches_details:

        print("\nNo matches found.")

        return

    folder = os.path.dirname(
        os.path.abspath(__file__)
    )

    safe_date = date.replace("/", "-")

    filename = os.path.join(
        folder,
        f"matches_{safe_date}.csv"
    )

    with open(
        filename,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "نوع البطولة",
                "الفريق الاول",
                "النتيجة",
                "الفريق الثاني",
                "الوقت"
            ]
        )

        writer.writeheader()

        writer.writerows(matches_details)

    print(f"\nSaved successfully to: {filename}")


def main():

    date = input(
        "Please enter a date (MM/DD/YYYY): "
    ).strip()

    driver = webdriver.Chrome()

    try:

        driver = get_page(driver, date)

        championships = find_championships(driver)

        print(
            "\nChampionships found:",
            len(championships)
        )

        if not championships:

            print("\nNo championship elements found.")

            print("\nFirst 2000 characters:")

            print(driver.page_source[:2000])

            return

        matches_details = extract_match_data(
            championships
        )

        save_to_csv(
            matches_details,
            date
        )

    finally:

        driver.quit()


if __name__ == "__main__":
    main()
