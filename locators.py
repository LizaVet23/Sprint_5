from selenium.webdriver.common.by import By


class Locators:

    #Страница регистрации
    # поле имя при регистрации 
    REG_FIELD_NAME = (By.XPATH,'//fieldset[1]/div/div/input[@class ="text input__textfield text_type_main-default"]')
    # поле email при регистрации 
    REG_FIELD_EMAIL = (By.XPATH,'//fieldset[2]/div/div/input[@class="text input__textfield text_type_main-default"]')
    #поле пароль при регистрации 
    REG_FIELD_PASSWORD = (By.XPATH,'//fieldset[3]/div/div/input[@class="text input__textfield text_type_main-default"]')
    #кнопка "Зарегистрироваться"
    REG_BUTTON = (By.XPATH,'//main/div/form/button[text() = "Зарегистрироваться"]')
    #надпись "Некоректный пароль" ???
    REG_INCORRECT_PASSWORD = (By.XPATH,'//main/div/form/fieldset[3]/div/p[text() ="Некорректный пароль"]')
    #ссылка "Вход"
    LINK_FOR_ENTRANCE_IN_REG_FORM = (By.XPATH,'//main/div/div/p/a[@class="Auth_link__1fOlj"]')


    #Главная страница
    #ссылка "Личный Кабинет"
    LINK_TO_PERSONAL_ACC_MAIN_PAGE = (By.XPATH,'/html/body/div/div/header/nav/a/p[text()="Личный Кабинет"]')
    #кнопка "Войти в акаунт"
    LOG_IN_ACCOUNT_MAIN_PAGE = (By.XPATH,'//main/section[2]/div/button[text()="Войти в аккаунт"]')
    #кнопка "Оформить заказ"
    BUTTON_PLACE_ORDER_MAIN_PAGE = (By.XPATH,'//main/section[2]/div/button[text()="Оформить заказ"]')
    #ссылка "Лента Заказов"
    LINK_TO_ORDER_FEED_PAGE = (By.XPATH,'//header/nav/ul/li[2]/a/p[@class="AppHeader_header__linkText__3q_va ml-2"]')
    #заголовок "Соберите бургер"
    HEADING_COLLECT_ORDER_IN_CONSTRUCTOR = (By.XPATH,'//main/section[1]/h1[text() = "Соберите бургер"]')
    #раздел "Соусы"
    LINK_TO_SAUCES_SECTION = (By.XPATH,'//main/section[1]/div[1]/div[2]/span[text() = "Соусы"]')
    #для состояния раздела "Соусы"/родитель
    STATUS_OF_SAUCES_SECTION = (By.XPATH,'//main/section[1]/div[1]/div[2]/span[text() = "Соусы"]/parent::div')
    #раздел "Начинки"
    LINK_TO_TOPPINGS_SECTION = (By.XPATH,'//main/section[1]/div[1]/div[3]/span[text() = "Начинки"]')
    #для состояния раздела "Начинки"/родитель
    STATUS_OF_TOPPINGS_SECTION = (By.XPATH,'//main/section[1]/div[1]/div[3]/span[text() = "Начинки"]/parent::div')
    #раздел "Булки"
    LINK_TO_BUN_SECTION = (By.XPATH,'//main/section[1]/div[1]/div[1]/span[text() = "Булки"]')
    #для состояния раздела "Булки"/родитель
    STATUS_OF_BUN_SECTION = (By.XPATH,'//main/section[1]/div[1]/div[1]/span[text() = "Булки"]/parent::div')


    #Страница входа/авторизации
    #заголовок "Вход"
    LOG_SING_ENTRANCE = (By.XPATH,'/html/body/div/div/main/div/h2[text() = "Вход"]')
    #поле email
    LOG_FIELD_EMAIL = (By.XPATH,'//fieldset[1]/div/div/input[@class="text input__textfield text_type_main-default"]')
    #поле Пароль
    LOG_FIELD_PASSWORD = (By.XPATH,'//fieldset[2]/div/div/input[@class="text input__textfield text_type_main-default"]')
    #кнопка "Вход"
    LOG_BUTTON_ENTRANCE = (By.XPATH,'//main/div/form/button[@class="button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_medium__3zxIa"]')
    #ссылка "Восстановить пароль"
    RESTORE_PASSWORD_LINK = (By.XPATH,'//div/div/p[2]/a[@class="Auth_link__1fOlj"]')


    #Страница восстановления пароля
    #ссылка "Вход"
    LINK_FOR_ENTRANCE_IN_PASS_RECOVERY = (By.XPATH,'//div/div/p/a[@class="Auth_link__1fOlj"]')


    #Страница личного кабинета
    #ссылка "Профиль"
    LINK_PROFILE_IN_PROFILE_PAGE = (By.XPATH,'//main/div/nav/ul/li[1]/a[text()="Профиль"]')
    #ссылка "Конструктор"
    LINK_CONSTRUCTOR_IN_PROFILE_PAGE = (By.XPATH,'//header/nav/ul/li[1]/a/p[text()="Конструктор"]')
    #лого stellar burgers
    MAIN_LOGO_IN_PROFILE_PAGE = (By.XPATH,'//header/nav/div[@class="AppHeader_header__logo__2D0X2"]')
    #кнопка "Выход"
    BUTTON_EXIT_IN_PROFILE_PAGE = (By.XPATH,'//main/div/nav/ul/li[3]/button[text()="Выход"]')

    #Страница ленты заказов
    #заголовок ленты заказов
    HEADING_ORDER_FEED_PAGE = (By.XPATH,'//main/div/h1[@class="text text_type_main-large mt-10 mb-5"]')
    #ссылка "Личный Кабинет"
    LINK_TO_PERSONAL_ACC_ORDER_FEED_PAGE = (By.XPATH,'//header/nav/a/p[@class="AppHeader_header__linkText__3q_va ml-2"]')