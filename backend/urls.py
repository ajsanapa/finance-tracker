from django.contrib import admin
from django.urls import path, include
from .views import dashboard
from .views import (
    dashboard,
    download_report,
    export_excel,
    chatbot,
    profile
)
urlpatterns = [

    path(
    'profile/',
    profile,
    name='profile'
),

    path(
    'chatbot/',
    chatbot,
    name='chatbot'
),

    path(
    'export-excel/',
    export_excel,
    name='export_excel'
),

    path('admin/', admin.site.urls),

    path('', dashboard, name='dashboard'),

    path(
    'download-report/',
    download_report,
    name='download_report'
),

path(
    'goals/',
    include('goals.urls')
),

    path('income/', include('income.urls')),

    path('expenses/', include('expenses.urls')),

    path('', include('accounts.urls')),

    path('budget/', include('budget.urls')),

    path(
    'export-excel/',
    export_excel,
    name='export_excel'
),
]