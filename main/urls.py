from django.urls import path
from .views import *

urlpatterns = [
    path('create/', quiz_creation, name='quiz_creation'),
    path('quiz/', quiz, name='quiz'),
    path('right/', right_page, name='right'),
    path('wrong/', wrong_page, name='wrong'),
]

