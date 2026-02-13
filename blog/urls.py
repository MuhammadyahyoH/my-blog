from django.urls import path

from blog.views import posts_view, index, detail_view

urlpatterns = [
    path('posts/', posts_view),
    path('', index),
    path('posts/1', detail_view),

]