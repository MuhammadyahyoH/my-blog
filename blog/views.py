from django.shortcuts import render


def posts_view(request):
    return render(request, 'posts.html')

def index(request):
    return render(request, 'index.html')

def detail_view(request):
    return render(request, 'detail.html')
