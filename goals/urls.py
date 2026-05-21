from django.urls import path
from .views import add_goal

urlpatterns = [

    path(
        'add/',
        add_goal,
        name='add_goal'
    ),
]