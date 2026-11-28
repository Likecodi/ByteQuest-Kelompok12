import random
from converter import binary_to_decimal, decimal_to_binary, is_binary_string, is_decimal_string

LEVELS = {
    1: {"name": "Pemula", "max_number": 15},
    2: {"name": "Menengah", "max_number": 255},
    3: {"name": "Sulit", "max_number": 1023},
}

class Question:
    def __init__(self, number, direction):
        self.number = number
        self.direction = direction
        if direction == "decimal_to_binary":
            self.display_value = number
            self.prompt = "Ubah angka desimal ini ke biner!"
            self.correct_answer = decimal_to_binary(number)
        else:
            self.display_value = decimal_to_binary(number)
            self.prompt = "Ubah bilangan biner ini ke desimal!"
            self.correct_answer = str(binary_to_decimal(self.display_value))

class GameSession:
    def __init__(self, level):
        if level not in LEVELS:
            raise ValueError("Level harus bernilai 1, 2, atau 3.")

        self.level = level
        self.level_name = LEVELS[level]["name"]
        self.max_number = LEVELS[level]["max_number"]
        self.questions = []
        self.current_index = 0
        self.score = 0
        self.correct_count = 0
        self.wrong_count = 0
        self.answered_current = False
        self.generate_questions()

    def generate_questions(self):
        directions = ["decimal_to_binary"] * 5 + ["binary_to_decimal"] * 5
        random.shuffle(directions)
        for direction in directions:
            number = random.randint(0, self.max_number)
            self.questions.append(Question(number, direction))

    def get_current_question(self):
        if self.is_finished():
            return None
        return self.questions[self.current_index]

    def check_answer(self, answer):
        question = self.get_current_question()
        if question is None or self.answered_current:
            return None

        if question.direction == "decimal_to_binary":
            if not is_binary_string(answer):
                raise ValueError("Jawaban harus berformat biner.")
            normalized_answer = answer.lstrip("0") or "0"
            normalized_correct = question.correct_answer.lstrip("0") or "0"
        else:
            if not is_decimal_string(answer):
                raise ValueError("Jawaban harus berformat desimal.")
            normalized_answer = str(int(answer))
            normalized_correct = str(int(question.correct_answer))

        self.answered_current = True
        if normalized_answer == normalized_correct:
            self.score += 10
            self.correct_count += 1
            return True

        self.wrong_count += 1
        return False

    def next_question(self):
        if not self.answered_current or self.is_finished():
            return False
        self.current_index += 1
        self.answered_current = False
        return True

    def is_finished(self):
        return self.current_index >= len(self.questions)

    def get_result(self):
        percentage = self.correct_count / len(self.questions) * 100
        if self.level == 1:
            predicate = "Ahli Biner Pemula"
        elif self.level == 2:
            predicate = "Ahli Biner Menengah"
        else:
            predicate = "Ahli Biner Teratas"

        return {
            "level_name": self.level_name,
            "score": self.score,
            "correct_count": self.correct_count,
            "wrong_count": self.wrong_count,
            "percentage": percentage,
            "predicate": predicate,
        }