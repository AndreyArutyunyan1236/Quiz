from django.shortcuts import render
from .models import Question

def quiz_view(request):
    question = Question.objects.all()

    return render(request, 'main/quiz.html', {'question': question})
