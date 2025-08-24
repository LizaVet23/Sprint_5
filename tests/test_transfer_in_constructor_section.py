import pytest
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators


class TestTransferInConstructor:


    @pytest.mark.parametrize(
        "section_links, status_locator",
        [
            ([Locators.LINK_TO_SAUCES_SECTION], Locators.STATUS_OF_SAUCES_SECTION),
            ([Locators.LINK_TO_TOPPINGS_SECTION], Locators.STATUS_OF_TOPPINGS_SECTION),
            ([Locators.LINK_TO_SAUCES_SECTION, Locators.LINK_TO_BUN_SECTION], Locators.STATUS_OF_BUN_SECTION)
        ]
    )

    def test_transfer_in_constructor_sections(self, log_in, section_links, status_locator):

        driver = log_in

        for link in section_links:

            driver.find_element(*link).click()


        assert driver.find_element(*status_locator).get_attribute('class') == Locators.CLASS_SELECTED_SECTION_OF_CONSTRUCTOR


              