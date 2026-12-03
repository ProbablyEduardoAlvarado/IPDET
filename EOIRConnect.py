## This will set up the Selenium connector to be able to use a firefox session to enter an Alien Registraton Number (A-Number)
## and nationality.  And will then query the internal storage to find the case information on EOIR's ACIS.
from selenium.webdriver.support.ui import WebDriverWait
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from ANumberInput import person


class EOIRConnect:
    """A class to establish the selenium webdriver and ultimately connect to EOIR, clear the terms and to call the
    Alien Registration info to look a case up.

    Attributes:
        terms_accept_button: Accepts the Terms to enter the site
        iddigit: Utilizes the CSS area and iterates the nine digit A-Number into the site
        nationality_input: Uses the NonCitizen object to key the nationality.  When entered, shall select the first option, as the information would have been validated prior to entry so the first option is viable.  Then submit to retrieve the EOIR case information. .

    """

    driver = webdriver.Firefox()

    # Establish explicit wait
    wait = WebDriverWait(driver, 10)

    driver.get("https://acis.eoir.justice.gov/en/")

    title = driver.title

    # Accept the terms of service
    terms_accept_button = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "div.ReactModal__Content button.btn")
        )
    )

    terms_accept_button.click()

    # Enter the A-Number across 9 input boxes
    for idx, digit in enumerate(person.anumber):
        iddigit = f"a12a4814-7490-4d69-9de2-1aee30f109ab-{idx}"

        digit_input = wait.until(
            EC.element_to_be_clickable((By.ID, iddigit))
        )

        digit_input.send_keys(str(digit))

    # Enter nationality retrieved from the NonCitizen object
    nationality_input = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "#react-select-3-input")
        )
    )

    nationality_input.send_keys(person.nationality)

    # Retrieve dynamically generated option ID
    option_id = wait.until(
        lambda d: d.find_element(
            By.CSS_SELECTOR, "#react-select-3-input"
        ).get_attribute("aria-activedescendant")
    )

    # Locate the highlighted nationality
    option = wait.until(
        EC.element_to_be_clickable((By.ID, option_id))
    )

    # Verify nationality before selecting
    # Remove the country code from EOIR's nationality option
    selected_nationality = option.text.split(" (")[0].strip()

    # Verify nationality before selecting
    if selected_nationality.casefold() == person.nationality.strip().casefold():
        option.click()
    else:
        raise ValueError(
            f"Nationality selection mismatch: "
            f"Expected {person.nationality}, "
            f"found {option.text}"
        )