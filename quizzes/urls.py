from . import views
from django.urls import path

app_name = "quizzes"

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('create/', views.create_quiz, name='create_quiz'),
    path('detail/<int:quiz_id>/', views.quiz_detail, name='quiz_detail')
]
