from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators


class TestLogOut:

    def test_log_out_from_personal_account_page(self, log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_PERSONAL_ACC_MAIN_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LINK_PROFILE_IN_PROFILE_PAGE)))  

        driver.find_element(*Locators.BUTTON_EXIT_IN_PROFILE_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LOG_BUTTON_ENTRANCE)))

        assert driver.current_url == site_main_page+login_page