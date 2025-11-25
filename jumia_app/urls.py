from django.urls import path
from jumia_app import views
urlpatterns = [
    path('', views.index, name='index'),
]
