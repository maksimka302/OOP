class MyName:
    """Клас для роботи з іменами користувачів"""

    total_names = 0  # змінна класу

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        self.domain = domain

        # Якщо ім'я не передали
        if name is None:
            name = "Anonymous"

        # Перевірка: тільки літери
        if not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        # Ім'я з великої літери
        self.name = name.capitalize()
        self.domain = domain

        # Лічильник об'єктів
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        """Повертає ім'я користувача"""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає email користувача"""
        return self.create_email()

    def create_email(self, domain=None) -> str:
     """Повертає email користувача"""
     if domain is None:
        domain = self.domain
     return f"{self.name}@{domain}"


    def count_letters(self) -> int:
        """Повертає кількість букв в імені"""
        return len(self.name)

    @classmethod
    def anonymous_user(cls):
        """Повертає анонімного користувача"""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Статичний метод привітання"""
        return f"You say: {message}"


# ПЕРЕВІРКА РОБОТИ 

print("Розпочинаємо створювати об'єкти!")

users = [
    MyName("Bohdan", "gmail.com"),
    MyName("Marta", "icloud.com"),
    MyName("Maksym", "outlook.com"),
    MyName(None)  # Anonymous
]


for user in users:
    print("-" * 40)
    print(user.whoami)
    print("ID:", user.my_id)
    print("Email:", user.my_email)
    print("Кількість букв:", user.count_letters())

print("-" * 40)
print(f"We are done. We create {MyName.total_names} names!")
print(MyName.say_hello("Привіт з ООП!"))
