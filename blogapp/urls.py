from django.urls import path
from . import views


urlpatterns = [
    path('', views.handle_blog),
    path('<python>/',views.python)
]