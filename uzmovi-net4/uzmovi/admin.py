from django.contrib import admin
from .models import Banner, Video

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("yozuv",)
@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("nomi", "janr", "davlati", "yili", "tili", "davomiyligi", "yosh", "izoh")