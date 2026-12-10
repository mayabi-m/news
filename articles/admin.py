
from django.contrib import admin
from .models import Article, Comment


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [CommentInline]
    list_display = ("title", "author", "body", "date")
    list_filter = ("date", "author")
    search_fields = ("title", "body")
    ordering = ("-date",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("comment", "author", "article")
    list_filter = ("author", "article")
    search_fields = ("comment", "author__username", "article__title")
