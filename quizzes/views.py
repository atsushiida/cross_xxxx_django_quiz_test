from django.http import HttpResponse
from django.shortcuts import redirect, render
from .models import Quiz
from .forms import CreateQuizForm

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quizzes/index.html', {'quizzes': quizzes})

def quiz_detail(request, quiz_id):
    quiz = Quiz.objects.get(id=quiz_id)
    is_author = request.user.is_authenticated and (quiz.author == request.user)

    if is_author:
        if request.method == 'POST':
            form = CreateQuizForm(request.POST, instance=quiz)
            if form.is_valid():
                form.save()
                return redirect('quizzes:quiz_list')
        else:
            form = CreateQuizForm(instance=quiz)
        # 編集画面はcreate_quiz.htmlを使う
        return render(request, 'quizzes/create_quiz.html', {'form': form, 'quiz': quiz, 'is_edit': True})
    else:
        return render(request, 'quizzes/detail.html', {'quiz': quiz, 'is_author': False})

def create_quiz(request):
    if not request.user.is_authenticated:
        return redirect('accounts:signup')
    if request.method == 'POST':
        form = CreateQuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.author = request.user
            quiz.save()
            return redirect('quizzes:quiz_list', quiz_id=quiz.id)
    else:
        form = CreateQuizForm()
    # 新規作成時はquizを渡さない
    return render(request, 'quizzes/create_quiz.html', {'form': form, 'is_edit': False})