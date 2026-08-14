from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def scroll_to_element(self, element):
        """Прокручивает элемент в зону видимости."""
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def click_element(self, element, use_js=False):
        """
        Надёжный клик по элементу.
        Пытается обычный клик, при перехвате использует JavaScript или ActionChains.
        """
        try:
            element.click()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            if use_js:
                self.driver.execute_script("arguments[0].click();", element)
            else:
                self.scroll_to_element(element)
                ActionChains(self.driver).move_to_element(element).click().perform()

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def get_text(self, locator):
        return self.wait_for_visible(locator).text
