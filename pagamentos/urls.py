from django.urls import path
from . import views

urlpatterns = [
    path('processar/', views.processar_pagamento, name='processar_pagamento'),
]