from django.contrib import admin

from .models import Article, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent")
    search_fields = ("name", "parent__name")


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category_path")
    list_filter = ("category",)
    search_fields = ("title", "content", "category__name")

    @admin.display(description="Category Path", ordering="category")
    def category_path(self, obj):
        return obj.category.get_full_path()
