import random
import string
from faker import Faker

# генерация случайного имени
class NameGenerator:
    def __init__(self):
        self.faker = Faker('ru_RU')
    def name_generation(self):  
        return self.faker.first_name()
        

#генерация случайного валидного пароля
class PasswordGenerator:
    def __init__(self):
        self.characters = string.ascii_letters+string.digits
    def generate_password(self):
        length = random.randint(6, 10)
        self.password = ''.join(random.choice(self.characters) for _ in range(length))
        return self.password



#генерация случайного валидного email
class EmaildGenerator:
    def __init__(self):
        self.characters = string.ascii_letters+string.digits
    def generate_email(self):
        length = random.randint(6, 10)
        domen = random.choice(['@mail.ru', '@yandex.ru', '@gmail.com', '@yahoo.com'])
        self.email = ''.join(random.choice(self.characters) for _ in range(length)) + domen
        return self.email



#генерация неверного пароля
class WrongPasswordGenerator:
    def __init__(self):
        self.characters = string.ascii_letters+string.digits
    def generate_wrong_password(self):
        length = random.randint(1, 5)
        self.wrong_password = ''.join(random.choice(self.characters) for _ in range(length))
        return self.wrong_password


