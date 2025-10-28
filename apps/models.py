from django.contrib.auth.models import User
from django.db.models import Model, TextField, ForeignKey, CharField, BooleanField, CASCADE, FloatField, DateTimeField


class Test(Model):
    title = CharField(max_length=255)
    description = TextField()
    created_by = ForeignKey(User, CASCADE, related_name='tests')

    def __str__(self):
        return self.title


class Question(Model):
    test = ForeignKey(Test,CASCADE, related_name='questions')
    text = CharField(max_length=500)

    def __str__(self):
        return self.text


class Choice(Model):
    question = ForeignKey(Question, CASCADE, related_name='choices')
    text = CharField(max_length=255)
    is_correct = BooleanField(default=False)

    def __str__(self):
        return self.text


class StudentAnswer(Model):
    student = ForeignKey(User, CASCADE, related_name='answers')
    question = ForeignKey(Question, CASCADE)
    selected_choice = ForeignKey(Choice, CASCADE)

    def __str__(self):
        return f"{self.student.username} → {self.question.text}"


class TestHistory(Model):
    user = ForeignKey(User, CASCADE, related_name='test_history')
    test = ForeignKey(Test, CASCADE)
    score = FloatField(null=True, blank=True)  # Agar baho berilsa
    completed_at = DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.test.title}"