from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from url_data import *
from constant_data import *
from locators import Locators
from pass_and_login_generation import NameGenerator, PasswordGenerator, EmaildGenerator, WrongPasswordGenerator

class TestRegistration:
    
    def test_success_registration(self, st_driver):

        driver = st_driver
        driver.get(site_main_page+registration_page)

        driver.find_element(*Locators.REG_FIELD_NAME).send_keys(NameGenerator().name_generation())
        driver.find_element(*Locators.REG_FIELD_EMAIL).send_keys(EmaildGenerator().generate_email())
        driver.find_element(*Locators.REG_FIELD_PASSWORD).send_keys(PasswordGenerator().generate_password())
        driver.find_element(*Locators.REG_BUTTON).click()

        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((Locators.LOG_SING_ENTRANCE)))
        
        assert driver.current_url == site_main_page+login_page

    
    def test_failed_registration_with_incorrect_password(self, st_driver):

        driver = st_driver
        driver.get(site_main_page+registration_page)

        driver.find_element(*Locators.REG_FIELD_NAME).send_keys(NameGenerator().name_generation())
        driver.find_element(*Locators.REG_FIELD_EMAIL).send_keys(EmaildGenerator().generate_email())
        driver.find_element(*Locators.REG_FIELD_PASSWORD).send_keys(WrongPasswordGenerator().generate_wrong_password())
        driver.find_element(*Locators.REG_BUTTON).click()
        
        assert driver.find_element(*Locators.REG_INCORRECT_PASSWORD).text == TEXT_VALUE_CORRECT_PASSWORD





