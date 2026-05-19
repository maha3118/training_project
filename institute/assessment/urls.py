from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('test/', views.test, name='test'),

    path('result/', views.result, name='result'),

    # 📊 NEW DASHBOARD PAGE
    path('dashboard/', views.dashboard, name='dashboard'),
]