from django.urls import path
from .views import Home, detail

urlpatterns = [
    path('', Home, name='home'),
    path('blog/<int:id>/', detail, name='detail'),
]