from django.urls import path
from . import views

urlpatterns=[
    path('', views.home, name='home'),

    path(
        'scheme/<int:scheme_id>/',
        views.scheme_detail,
        name='scheme_detail'
    ),
    path('ai/', views.ai_assistant, name='ai_assistant'),
]