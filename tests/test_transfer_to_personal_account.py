from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators


class TestTransitionToPersonalAccount:

    def test_transition_to_personal_account_from_main_page(self,log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_PERSONAL_ACC_MAIN_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LINK_PROFILE_IN_PROFILE_PAGE)))

        assert driver.current_url == site_main_page+personal_account_page

    
    def test_transition_to_personal_account_from_order_feed_page(self, log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_ORDER_FEED_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.HEADING_ORDER_FEED_PAGE)))

        driver.find_element(*Locators.LINK_TO_PERSONAL_ACC_ORDER_FEED_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LINK_PROFILE_IN_PROFILE_PAGE)))

        assert driver.current_url == site_main_page+personal_account_page

