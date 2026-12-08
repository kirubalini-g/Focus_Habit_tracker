from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('add/', views.add_habit, name='add_habit'),
    path('mark/<int:habit_id>/', views.mark_done, name='mark_done'),
    path('delete/<int:habit_id>/', views.delete_habit, name='delete_habit'),
    path('ai-review/', views.ai_review, name='ai_review'),
]