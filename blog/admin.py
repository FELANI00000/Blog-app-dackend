from django.contrib import admin
from .models import Category, Blog, Comment, Like

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)

class BlogAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'created_at', 'updated_at', 'comments_count', 'likes_count')
    search_fields = ('title', 'content')
    list_filter = ('category',)

class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'blog', 'created_at')
    search_fields = ('text',)
    list_filter = ('blog',)

class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'blog', 'user', 'number_of_likes', 'created_at')
    search_fields = ('user',)
    list_filter = ('blog',)

# Register your models here.
admin.site.register(Category, CategoryAdmin)
admin.site.register(Blog, BlogAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Like, LikeAdmin)
