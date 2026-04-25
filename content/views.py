from django.shortcuts import render

from .models import Article, Category


def home(request):
    root_categories = Category.objects.filter(parent__isnull=True).order_by("name")
    return render(
        request,
        "content/home.html",
        {"root_categories": root_categories},
    )


def category_detail(request, pk):
    category = Category.objects.select_related("parent").filter(pk=pk).first()
    if category is None:
        return render(
            request,
            "content/message.html",
            {
                "message_title": "Category Not Found",
                "message_text": "The selected category does not exist or may have been removed.",
            },
            status=404,
        )

    subcategories = category.children.all().order_by("name")
    articles = category.articles.all().order_by("title")
    return render(
        request,
        "content/category_detail.html",
        {
            "category": category,
            "subcategories": subcategories,
            "articles": articles,
        },
    )


def article_detail(request, pk):
    article = (
        Article.objects.select_related("category", "category__parent")
        .filter(pk=pk)
        .first()
    )
    if article is None:
        return render(
            request,
            "content/message.html",
            {
                "message_title": "Article Not Found",
                "message_text": "The selected article does not exist or may have been removed.",
            },
            status=404,
        )

    return render(
        request,
        "content/article_detail.html",
        {
            "article": article,
            "has_content": bool(article.content and article.content.strip()),
        },
    )
