from django.urls import path
from .views import add_budget


urlpatterns = [

    path(
        'add/',
        add_budget,
        name='add_budget'
    ),

]

from django.urls import path
from .views import add_budget


urlpatterns = [

    path(
        'add/',
        add_budget,
        name='add_budget'
    ),

]