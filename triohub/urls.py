from django.urls import path
import triohub.views as views

app_name = 'triohub'

urlpatterns = [
    path('hello', views.hello_word, name='home'),
]
