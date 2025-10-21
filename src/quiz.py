import random
from config.constants import QUIZ_TYPES

class Quiz:
    def __init__(self):
        self.question = ""
        self.options = []
        self.correct_answer = ""
        self.active = False
        self.quiz_type = ""

    def start_quiz(self, quiz_type=None):
        if quiz_type is None:
            quiz_type = random.choice(QUIZ_TYPES)
        self.quiz_type = quiz_type

        if quiz_type == 'math':
            self.generate_math_quiz()
        elif quiz_type == 'spelling':
            self.generate_spelling_quiz()
        elif quiz_type == 'shapes':
            self.generate_shapes_quiz()
        elif quiz_type == 'colors':
            self.generate_colors_quiz()
        elif quiz_type == 'numbers':
            self.generate_numbers_quiz()
        elif quiz_type == 'fruits':
            self.generate_fruits_quiz()
        elif quiz_type == 'vehicles':
            self.generate_vehicles_quiz()

        self.active = True

    def generate_math_quiz(self):
        """Generate a simple math question"""
        operations = ['+', '-', '*']
        op = random.choice(operations)
        if op == '+':
            a = random.randint(1, 20)
            b = random.randint(1, 20)
            self.question = f"What is {a} + {b}?"
            self.correct_answer = str(a + b)
        elif op == '-':
            a = random.randint(10, 30)
            b = random.randint(1, a)
            self.question = f"What is {a} - {b}?"
            self.correct_answer = str(a - b)
        else:  # multiplication
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            self.question = f"What is {a} × {b}?"
            self.correct_answer = str(a * b)

        # generate wrong options
        wrongs = []
        while len(wrongs) < 3:
            wrong = str(int(self.correct_answer) + random.randint(-5, 5))
            if wrong != self.correct_answer and wrong not in wrongs and int(wrong) >= 0:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_spelling_quiz(self):
        """Generate a simple spelling question"""
        words = ['cat', 'dog', 'run', 'jump', 'play', 'sun', 'moon', 'star', 'tree', 'house']
        word = random.choice(words)
        self.question = f"How do you spell '{word}'?"
        self.correct_answer = word
        # generate wrong options
        wrongs = []
        while len(wrongs) < 3:
            wrong = ''.join(random.sample(word, len(word)))  # scramble letters
            if wrong != word and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_shapes_quiz(self):
        """Generate a shapes question"""
        shapes = ['circle', 'square', 'triangle', 'rectangle', 'star', 'heart']
        shape = random.choice(shapes)
        self.question = f"What shape is this? (Imagine a {shape})"
        self.correct_answer = shape
        # generate wrong options
        wrongs = []
        all_shapes = shapes.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_shapes)
            if wrong != shape and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_colors_quiz(self):
        """Generate a colors question"""
        colors = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'pink', 'black', 'white']
        color = random.choice(colors)
        self.question = f"What color is this? (Imagine {color})"
        self.correct_answer = color
        # generate wrong options
        wrongs = []
        all_colors = colors.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_colors)
            if wrong != color and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_numbers_quiz(self):
        """Generate a numbers question"""
        numbers = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
        number_word = random.choice(numbers)
        number_map = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5',
                     'six': '6', 'seven': '7', 'eight': '8', 'nine': '9', 'ten': '10'}
        self.question = f"What number is '{number_word}'?"
        self.correct_answer = number_map[number_word]
        # generate wrong options
        wrongs = []
        all_numbers = list(number_map.values())
        while len(wrongs) < 3:
            wrong = random.choice(all_numbers)
            if wrong != self.correct_answer and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_fruits_quiz(self):
        """Generate a fruits question"""
        fruits = ['apple', 'banana', 'orange', 'grape', 'strawberry', 'watermelon', 'pineapple', 'cherry']
        fruit = random.choice(fruits)
        self.question = f"What fruit is this? (Imagine a {fruit})"
        self.correct_answer = fruit
        # generate wrong options
        wrongs = []
        all_fruits = fruits.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_fruits)
            if wrong != fruit and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_vehicles_quiz(self):
        """Generate a vehicles question"""
        vehicles = ['car', 'bus', 'truck', 'bicycle', 'motorcycle', 'train', 'airplane', 'boat']
        vehicle = random.choice(vehicles)
        self.question = f"What vehicle is this? (Imagine a {vehicle})"
        self.correct_answer = vehicle
        # generate wrong options
        wrongs = []
        all_vehicles = vehicles.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_vehicles)
            if wrong != vehicle and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def check_answer(self, answer):
        correct = answer == self.correct_answer
        self.active = False
        return correct
