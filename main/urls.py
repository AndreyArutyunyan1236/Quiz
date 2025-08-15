from django.urls import path
from .views import *

urlpatterns = [
    path('create/', quiz_creation, name='quiz_creation'),
    path('quiz/', quiz, name='quiz'),
]

