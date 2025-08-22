from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators


class TestTransitionFromPersonalAccountToConstructor:


    def test_entrance_to_constructor_with_click_on_constructor(self, log_in):


        driver = log_in

        driver.find_element(*Locators.LINK_TO_PERSONAL_ACC_MAIN_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LINK_PROFILE_IN_PROFILE_PAGE)))

        driver.find_element(*Locators.LINK_CONSTRUCTOR_IN_PROFILE_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.BUTTON_PLACE_ORDER_MAIN_PAGE)))
        
        assert driver.find_element(*Locators.HEADING_COLLECT_ORDER_IN_CONSTRUCTOR).text == TEXT_VALUE_ASSEMBLE_BURGER


    def test_entrance_to_constructor_with_click_on_logo(self, log_in):

        driver = log_in

        driver.find_element(*Locators.LINK_TO_PERSONAL_ACC_MAIN_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LINK_PROFILE_IN_PROFILE_PAGE)))

        driver.find_element(*Locators.MAIN_LOGO_IN_PROFILE_PAGE).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.BUTTON_PLACE_ORDER_MAIN_PAGE)))
        
        assert driver.find_element(*Locators.HEADING_COLLECT_ORDER_IN_CONSTRUCTOR).text == TEXT_VALUE_ASSEMBLE_BURGER