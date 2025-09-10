from django.contrib import admin
from . import models

# Register your models here.
admin.site.register(models.Category)
admin.site.register(models.Author)
# admin.site.register(models.Blog)
admin.site.register(models.Reply)

@admin.register(models.Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("title","created_at")
    search_fields = ("title",)

@admin.register(models.GeneralInfo)
class GeneralInfoAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'location')

# ADMIN
# Username (leave blank to use 'hp'): admin
# Email address: admin@email.com
# Password: 12345

# Username (leave blank to use 'hp'): me_user
# Email address: me@gmail.com
# Password: meme12