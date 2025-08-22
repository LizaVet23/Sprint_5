from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators


class TestTransferInConstructor:

    def test_transfer_to_sauces_section(self, log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_SAUCES_SECTION).click()

        assert driver.find_element(*Locators.STATUS_OF_SAUCES_SECTION).get_attribute('class') == CLASS_SELECTED_SECTION_OF_CONSTRUCTOR


    def test_transfer_to_toppings_section(self, log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_TOPPINGS_SECTION).click()  

        assert driver.find_element(*Locators.STATUS_OF_TOPPINGS_SECTION).get_attribute('class') == CLASS_SELECTED_SECTION_OF_CONSTRUCTOR

    
    def test_transfer_to_bun_section(self, log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_SAUCES_SECTION).click()
        driver.find_element(*Locators.LINK_TO_BUN_SECTION).click()
         
        assert driver.find_element(*Locators.STATUS_OF_BUN_SECTION).get_attribute('class') == CLASS_SELECTED_SECTION_OF_CONSTRUCTOR
              