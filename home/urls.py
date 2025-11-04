from django.urls import path
from .views import home_page_view, about_page_view, skills_page_view, experience_page_view, contact_page_view

app_name = 'home'

urlpatterns = [
    path('', home_page_view, name='home_page'),
    path('about/', about_page_view, name='about'),
    path('skills', skills_page_view, name='skills'),
    path('experience', experience_page_view, name='experience'),
    path('contact', contact_page_view, name='contact'),
]