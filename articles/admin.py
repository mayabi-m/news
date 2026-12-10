
from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "body", "date")
    list_filter = ("date", "author")
    search_fields = ("title", "body")
    ordering = ("-date",)
