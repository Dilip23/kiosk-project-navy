from django.urls import path

from . import views

app_name = "content"

urlpatterns = [
    path("", views.home, name="home"),
    path("categories/<int:pk>/", views.category_detail, name="category_detail"),
    path("articles/<int:pk>/", views.article_detail, name="article_detail"),
]
