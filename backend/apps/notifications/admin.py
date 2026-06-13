from django.contrib import admin

from .models import TravelNotice, NoticeTemplate


@admin.register(TravelNotice)
class TravelNoticeAdmin(admin.ModelAdmin):
    list_display = ("title", "route", "notice_type", "publish_at", "is_sent")
    list_filter = ("notice_type", "is_sent")
    search_fields = ("title", "route__title")


@admin.register(NoticeTemplate)
class NoticeTemplateAdmin(admin.ModelAdmin):
    list_display = ("name", "notice_type", "title", "is_system", "created_at")
    list_filter = ("notice_type", "is_system")
    search_fields = ("name", "title")
    readonly_fields = ("is_system", "created_at")
