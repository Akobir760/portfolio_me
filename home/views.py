from django.shortcuts import render

def home_page_view(request):
    return render(request, template_name="index.html")

def about_page_view(request):
    return render(request, template_name='about.html')

def skills_page_view(request):
    return render(request, template_name="skills.html")

def experience_page_view(request):
    return render(request, template_name="experience.html")


def contact_page_view(request):
    return render(request, template_name="contact.html")