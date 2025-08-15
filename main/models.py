from django.db import models

class Question(models.Model):
    question = models.CharField(max_length=300)
    right_answer = models.CharField(max_length=100)
    wrong_answer_1 = models.CharField(max_length=100)
    wrong_answer_2 = models.CharField(max_length=100)
    wrong_answer_3 = models.CharField(max_length=100)

    def __str__(self):
        return self.question