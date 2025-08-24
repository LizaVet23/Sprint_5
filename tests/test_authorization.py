from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators


class TestAuthorization:

    def test_authorization_with_button_on_main_page(self, st_driver):

        driver = st_driver 
        driver.get(site_main_page)

        driver.find_element(*Locators.LOG_IN_ACCOUNT_MAIN_PAGE).click()  

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LOG_SING_ENTRANCE)))

        driver.find_element(*Locators.LOG_FIELD_EMAIL).send_keys(real_login)
        driver.find_element(*Locators.LOG_FIELD_PASSWORD).send_keys(real_password)
        driver.find_element(*Locators.LOG_BUTTON_ENTRANCE).click()  

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.BUTTON_PLACE_ORDER_MAIN_PAGE)))

        assert driver.find_element(*Locators.BUTTON_PLACE_ORDER_MAIN_PAGE).text == TEXT_VALUE_PLACE_AN_ORDER
    
    
    def test_authorization_from_personal_account_page(self, st_driver):

        driver = st_driver 
        driver.get(site_main_page+login_page)

        driver.find_element(*Locators.LOG_FIELD_EMAIL).send_keys(real_login)
        driver.find_element(*Locators.LOG_FIELD_PASSWORD).send_keys(real_password)
        driver.find_element(*Locators.LOG_BUTTON_ENTRANCE).click()  

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.BUTTON_PLACE_ORDER_MAIN_PAGE)))

        assert driver.find_element(*Locators.BUTTON_PLACE_ORDER_MAIN_PAGE).text == TEXT_VALUE_PLACE_AN_ORDER

    
    def test_authorization_with_button_entrance_in_reg_page(self, st_driver):

        driver = st_driver
        driver.get(site_main_page+registration_page)

        driver.find_element(*Locators.LINK_FOR_ENTRANCE_IN_REG_FORM).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LOG_SING_ENTRANCE)))

        driver.find_element(*Locators.LOG_FIELD_EMAIL).send_keys(real_login)
        driver.find_element(*Locators.LOG_FIELD_PASSWORD).send_keys(real_password)
        driver.find_element(*Locators.LOG_BUTTON_ENTRANCE).click()  

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.BUTTON_PLACE_ORDER_MAIN_PAGE)))

        assert driver.find_element(*Locators.BUTTON_PLACE_ORDER_MAIN_PAGE).text == TEXT_VALUE_PLACE_AN_ORDER

    def test_authorization_from_password_recovery_page(self, st_driver):

        driver = st_driver
        driver.get(site_main_page+password_recovery_page)

        driver.find_element(*Locators.LINK_FOR_ENTRANCE_IN_PASS_RECOVERY).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LOG_SING_ENTRANCE)))

        driver.find_element(*Locators.LOG_FIELD_EMAIL).send_keys(real_login)
        driver.find_element(*Locators.LOG_FIELD_PASSWORD).send_keys(real_password)
        driver.find_element(*Locators.LOG_BUTTON_ENTRANCE).click()  

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.BUTTON_PLACE_ORDER_MAIN_PAGE)))

        assert driver.find_element(*Locators.BUTTON_PLACE_ORDER_MAIN_PAGE).text == TEXT_VALUE_PLACE_AN_ORDER




