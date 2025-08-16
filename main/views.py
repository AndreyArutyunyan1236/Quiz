from django.shortcuts import render, redirect
from .models import Question
from .forms import QuestionForm
import random as rd


def quiz_creation(request):
    q_form = QuestionForm()

    if request.method == 'POST':
        q_form = QuestionForm(request.POST)
        if q_form.is_valid():
            q_form.save()
            return redirect('quiz')

    context = {
        'form': q_form,
    }

    return render(request, 'main/create.html', context)


def quiz(request):
    quest = Question.objects.all()
    questions_with_answers = []

    for q in quest:
        answers = [q.right_answer, q.wrong_answer_1, q.wrong_answer_2, q.wrong_answer_3]
        rd.shuffle(answers)
        questions_with_answers.append({
            'question': q,
            'answers': answers,
        })

    context = {
        'questions': questions_with_answers
    }
    return render(request, 'main/quiz.html', context)


def right_page(request):
    return render(request, 'main/right.html')

def wrong_page(request):
    return render(request, 'main/wrong.html')