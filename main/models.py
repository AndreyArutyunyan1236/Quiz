from django.db import models

class Question(models.Model):
    question = models.CharField(max_length=300)
    answer1 = models.CharField(max_length=100)
    answer2 = models.CharField(max_length=100)
    answer3 = models.CharField(max_length=100)
    answer4 = models.CharField(max_length=100)

    def __str__(self):
        return self.question