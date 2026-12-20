class InterviewEngine:
    def __init__(self, questions):
        self.questions = questions
        self.index = 0
        self.history = []

    def current(self):
        return self.questions[self.index] if self.index < len(self.questions) else None

    def submit(self, answer, evaluation):
        question = self.current()
        self.history.append({"question": question, "answer": answer, "evaluation": evaluation})
        self.index += 1

    @property
    def complete(self):
        return self.index >= len(self.questions)
