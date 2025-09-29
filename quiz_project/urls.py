from django.contrib import admin
from django.urls import include, path

handler404 = 'quiz_project.views.handler404'

urlpatterns = [
    path('', include('quizzes.urls')),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
]
