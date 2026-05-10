import random
import time

print("Добро пожаловать в викторину с карточками \nЗдесь вы сможете создавать свои собственные карточки и проверять свои знания")

class Flashcard:
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer


class FlashcardApp:
    def __init__(self):
        self.flashcards = []
        self.score = 0

    def add_flashcard(self, question, answer):
        self.flashcards.append(Flashcard(question, answer))
        print("Карточка добавлена")

    def start_quiz(self):
        if not self.flashcards:
            print("Нет карточек для викторины")
            return
        print('У вас есть 30 секунд на каждый вопрос')
        for flashcard in self.flashcards:
            print("Вопрос:", flashcard.question)
            start_time = time.time()
            answer = input("Ваш ответ: ")
            elapsed_time = time.time() - start_time
            if elapsed_time > 30:
                print("Время вышло! Правильный ответ:", flashcard.answer)
            elif answer.lower() == flashcard.answer.lower():
                print("Правильно")
                self.score += 1
            else:
                print(f"Неправильно. Правильный ответ: {flashcard.answer}")
        self.score = 0
        random.shuffle(self.flashcards)
        print('Викторина окончена')

time.sleep(5)
print("Чтобы начать викторину, вы должны зарегестрироватся")
login = input("Введите ваш логин:")

while True:
    password = input("Введите ваш пароль:")
    if len(password) < 5:
        print("Пароль должен быть не менее 5 символов")
    else:
        break

print(f"Добро пожаловать, {login}")
time.sleep(1)

app = FlashcardApp()

while True:
    print("\n1. Добавить карточку")
    print("2. Начать викторину")
    print("3. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        q = input("Введите вопрос:")
        a = input("Введите ответ:")
        app.add_flashcard(q, a)

    elif choice == "2":
        app.start_quiz()

    elif choice == "3":
        print("До свидания")
        break

    else:
        print("Неверный выбор")