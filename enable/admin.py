from django.contrib import admin
from .models import Member, Concert, Comment


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'status', 'publish', 'likes')
    list_filter = ('status', 'role')
    search_fields = ('name', 'bio')
    prepopulated_fields = {'slug': ('name',)}
    date_hierarchy = 'publish'
    ordering = ('status', 'publish')


@admin.register(Concert)
class ConcertAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'venue', 'city')
    list_filter = ('city', 'date')
    search_fields = ('title', 'venue')
    date_hierarchy = 'date'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'member', 'created', 'active')
    list_filter = ('active', 'created')
    search_fields = ('name', 'email', 'body')
