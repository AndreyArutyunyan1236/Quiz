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
    question_list = []
    question: str = ''

    for q in quest:
        question = q.question
        right = q.right_answer
        wrong1 = q.wrong_answer_1
        wrong2 = q.wrong_answer_2
        wrong3 = q.wrong_answer_3

        question_list = [right, wrong1, wrong2, wrong3]

        rd.shuffle(question_list)

    context = {
        'quest': quest,
        'question': question,
        'list': question_list,
    }
    
    return render(request, 'main/quiz.html', context)

