from selenium.webdriver.common.by import By


class Locators:

    #Страница регистрации
    # поле имя при регистрации 
    REG_FIELD_NAME = (By.XPATH,'//label[text()="Имя"]/following::input')
    # поле email при регистрации 
    REG_FIELD_EMAIL = (By.XPATH,'//label[text()="Email"]/following::input')
    #поле пароль при регистрации 
    REG_FIELD_PASSWORD = (By.XPATH,'//label[text()="Пароль"]/following::input')
    #кнопка "Зарегистрироваться"
    REG_BUTTON = (By.XPATH,'//button[text() = "Зарегистрироваться"]')
    #надпись "Некоректный пароль" ???
    REG_INCORRECT_PASSWORD = (By.XPATH,'//p[text() ="Некорректный пароль"]')
    #ссылка "Вход"
    LINK_FOR_ENTRANCE_IN_REG_FORM = (By.XPATH,'//a[text()="Войти"]')


    #Главная страница
    #ссылка "Личный Кабинет"
    LINK_TO_PERSONAL_ACC_MAIN_PAGE = (By.XPATH,'//p[text()="Личный Кабинет"]')
    #кнопка "Войти в акаунт"
    LOG_IN_ACCOUNT_MAIN_PAGE = (By.XPATH,'//button[text()="Войти в аккаунт"]')
    #кнопка "Оформить заказ"
    BUTTON_PLACE_ORDER_MAIN_PAGE = (By.XPATH,'//button[text()="Оформить заказ"]')
    #ссылка "Лента Заказов"
    LINK_TO_ORDER_FEED_PAGE = (By.XPATH,'//p[text()="Лента Заказов"]')
    #заголовок "Соберите бургер"
    HEADING_COLLECT_ORDER_IN_CONSTRUCTOR = (By.XPATH,'//h1[text() = "Соберите бургер"]')
    #раздел "Соусы"
    LINK_TO_SAUCES_SECTION = (By.XPATH,'//span[text() = "Соусы"]')
    #для состояния раздела "Соусы"/родитель
    STATUS_OF_SAUCES_SECTION = (By.XPATH,'//span[text() = "Соусы"]/parent::div')
    #раздел "Начинки"
    LINK_TO_TOPPINGS_SECTION = (By.XPATH,'//span[text() = "Начинки"]')
    #для состояния раздела "Начинки"/родитель
    STATUS_OF_TOPPINGS_SECTION = (By.XPATH,'//span[text() = "Начинки"]/parent::div')
    #раздел "Булки"
    LINK_TO_BUN_SECTION = (By.XPATH,'//span[text() = "Булки"]')
    #для состояния раздела "Булки"/родитель
    STATUS_OF_BUN_SECTION = (By.XPATH,'//span[text() = "Булки"]/parent::div')
    #значения класса выбранного раздела конструктора
    CLASS_SELECTED_SECTION_OF_CONSTRUCTOR = 'tab_tab__1SPyG tab_tab_type_current__2BEPc pt-4 pr-10 pb-4 pl-10 noselect'
    #значения класса не выбранного раздела конструктора
    CLASS_SELECTED_NOT_SECTION_OF_CONSTRUCTOR = 'tab_tab__1SPyG  pt-4 pr-10 pb-4 pl-10 noselect'


    #Страница входа/авторизации
    #заголовок "Вход"
    LOG_SING_ENTRANCE = (By.XPATH,'//h2[text() = "Вход"]')
    #поле email
    LOG_FIELD_EMAIL = (By.XPATH,'//label[text()="Email"]/following::input')
    #поле Пароль
    LOG_FIELD_PASSWORD = (By.XPATH,'//label[text()="Пароль"]/following::input')
    #кнопка "Вход"
    LOG_BUTTON_ENTRANCE = (By.XPATH,'//button[text()="Войти"]')
    #ссылка "Восстановить пароль"
    RESTORE_PASSWORD_LINK = (By.XPATH,'//a[text()="Восстановить пароль"]')


    #Страница восстановления пароля
    #ссылка "Вход"
    LINK_FOR_ENTRANCE_IN_PASS_RECOVERY = (By.XPATH,'//a[@class="Auth_link__1fOlj"]')


    #Страница личного кабинета
    #ссылка "Профиль"
    LINK_PROFILE_IN_PROFILE_PAGE = (By.XPATH,'//a[text()="Профиль"]')
    #ссылка "Конструктор"
    LINK_CONSTRUCTOR_IN_PROFILE_PAGE = (By.XPATH,'//p[text()="Конструктор"]')
    #лого stellar burgers
    MAIN_LOGO_IN_PROFILE_PAGE = (By.XPATH,'//div[@class="AppHeader_header__logo__2D0X2"]')
    #кнопка "Выход"
    BUTTON_EXIT_IN_PROFILE_PAGE = (By.XPATH,'//button[text()="Выход"]')

    #Страница ленты заказов
    #заголовок ленты заказов
    HEADING_ORDER_FEED_PAGE = (By.XPATH,'//h1[@class="text text_type_main-large mt-10 mb-5"]')
    #ссылка "Личный Кабинет"
    LINK_TO_PERSONAL_ACC_ORDER_FEED_PAGE = (By.XPATH,'//p[text()="Личный Кабинет"]')