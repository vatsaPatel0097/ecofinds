from django.urls import path
from . import views

app_name = 'market'

urlpatterns = [
    path('', views.home, name='home'),            # homepage / feed
    path('about/', views.about, name='about'),    # placeholder
]
