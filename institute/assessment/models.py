from django.db import models


class Question(models.Model):
    department = models.CharField(max_length=100)
    subtopic = models.CharField(max_length=100, default="General")

    question_text = models.TextField()

    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)

    correct_answer = models.CharField(max_length=200)

    def __str__(self):
        return self.question_text


class Result(models.Model):
    student_name = models.CharField(max_length=100)
    trainer_name = models.CharField(max_length=100, default="Trainer")
    department = models.CharField(max_length=100)

    score = models.IntegerField(default=0)
    total = models.IntegerField(default=0)
    percentage = models.FloatField(default=0)

    result = models.CharField(max_length=20, default="PASS")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.department} - {self.percentage}%"