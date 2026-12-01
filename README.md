# Python Web Scraping

A collection of practical web scraping projects built with **Python** and **Selenium**.

This repository contains multiple scraping projects focused on extracting, processing, and storing structured data from different websites using browser automation.

## 🚀 Projects

### 1. YallaKora Scraper

Scrapes football match data from YallaKora.

**Extracted data:**

- Championship name
- First team
- Second team
- Match result
- Match time

**Features:**

- Scrapes matches for a specific date
- Handles multiple championships
- Extracts structured match information
- Saves the results to a CSV file
- Supports Arabic data using UTF-8 encoding

**Technologies:**

- Python
- Selenium
- Chrome WebDriver
- CSV

---

### 2. VisaIndex Scraper

Scrapes visa information from VisaIndex based on the selected country.

**Extracted data:**

- Visa Free Access countries
- Visa On Arrival countries
- ETA countries

**Features:**

- Retrieves available countries
- Searches for a specific country
- Extracts visa-related information
- Displays scraped data in the terminal
- Uses Selenium to interact with web pages and retrieve content

**Technologies:**

- Python
- Selenium
- Chrome WebDriver

---

### 3. Books to Scrape

A web scraping project built using the training website **Books to Scrape**.

The scraper collects book information across multiple pages.

**Extracted data:**

- Book title
- Price
- Availability
- Rating

**Features:**

- Scrapes multiple pages
- Handles pagination
- Collects structured book data
- Scrapes 50 pages
- Saves the collected data to a CSV file

**Technologies:**

- Python
- Selenium
- Chrome WebDriver
- CSV

---

## 🛠️ Technologies & Concepts

- Python
- Selenium WebDriver
- Chrome WebDriver
- Browser Automation
- Web Scraping
- HTML Element Selection
- CSS Selectors
- Explicit Waits
- Dynamic Content Extraction
- Pagination
- Data Extraction
- Data Cleaning
- CSV File Handling
- Basic Error Handling

## 📂 Repository Structure

```text
python-web-scraping/
│
├── books_scrapper/
│   └── books_scraper.py
│
├── visaindex_scapper/
│   └── visaindex_scraper.py
│
├── yallakora_scrapper/
│   └── yallakora_scraper.py
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/maZen04/python-web-scraping.git
```

Navigate to the repository:

```bash
cd python-web-scraping
```

Install all required dependencies:

```bash
pip install -r requirements.txt
```

The required Python libraries are listed in `requirements.txt`.

Make sure Google Chrome is installed. Selenium Manager can automatically manage the required ChromeDriver in supported environments.

## ▶️ Running the Projects

Navigate to the desired project folder and run its Python script.

For example:

```bash
python books_scraper.py
```

or:

```bash
python visaindex_scraper.py
```

or:

```bash
python yallakora_scraper.py
```

## 📊 Output

Depending on the project, scraped data can be:

- Displayed directly in the terminal
- Saved as CSV files
- Displayed through a Tkinter graphical interface
- Processed into structured Python data

## 🎯 Purpose

The purpose of this repository is to practice and demonstrate practical **Python Web Scraping** skills, including:

1. Automating web browsers using Selenium
2. Navigating web pages
3. Locating and interacting with HTML elements
4. Extracting data from web pages
5. Handling dynamically loaded content
6. Using explicit waits
7. Handling multiple pages and pagination
8. Cleaning and structuring extracted data
9. Exporting data to CSV

## 📦 Requirements

The project dependencies are listed in [`requirements.txt`](requirements.txt).

## 👨‍💻 Author

**Mazen Ayman**

GitHub: [@maZen04](https://github.com/maZen04)
