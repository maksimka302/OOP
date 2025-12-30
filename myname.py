class MyName:

    total_names = 0  

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        self.domain = domain

        if name is None:
            name = "Anonymous"

        if not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = name.capitalize()
        self.domain = domain

        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        return self.create_email()
    
    @property
    def full_name(self) -> str:
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain=None) -> str:
     if domain is None:
        domain = self.domain
     return f"{self.name}@{domain}"


    def count_letters(self) -> int:
        return len(self.name)
    
    @classmethod
    def save_all_users(cls, filename="users.txt") -> None:
        with open(filename, "w", encoding="utf-8") as file:
            for user in cls.all_users:
                file.write(user.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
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
    print(user.full_name)


print("-" * 40)
print(f"We are done. We create {MyName.total_names} names!")
print(MyName.say_hello("Привіт з ООП!"))
