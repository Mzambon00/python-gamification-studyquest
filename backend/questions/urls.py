from django.urls import path
from . import views

urlpatterns = [
    path('submit/<int:question_id>/', views.submit_solution, name='submit_solution'),
    path('hint/<int:question_id>/', views.get_hint, name='get_hint'),
    path('user-stats/', views.get_user_stats, name='user_stats'),
]