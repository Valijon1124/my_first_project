from django.contrib import admin
from news_app.models import News, Category, Contact

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', "slug", 'publish_time', 'status']
    list_filter = ['status', 'created_time', 'updated_time']
    ordering = ['status', 'publish_time']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'body']
    date_hierarchy = 'publish_time'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id','name']

admin.site.register(Contact)
