from django.contrib import admin
from .models import Profile, ResourceCategory, Resource, ResourceRequest, RequestReport

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name","user","role","phone","is_phone_verified")
    list_filter = ("role","is_phone_verified")
    search_fields = ("full_name","user__username","phone")

@admin.register(ResourceCategory)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)

@admin.action(description="Approve selected resource submissions")
def approve_resources(modeladmin, request, queryset):
    queryset.update(approval_status="approved", approved_by=request.user)

@admin.action(description="Reject selected resource submissions")
def reject_resources(modeladmin, request, queryset):
    queryset.update(approval_status="rejected", approved_by=request.user)

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title","category","provider","quantity","location","approval_status","created_at")
    list_filter = ("approval_status","category")
    search_fields = ("title","provider__username","location")
    actions = [approve_resources,reject_resources]

@admin.register(ResourceRequest)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("id","requester","category","quantity","priority","status","is_flagged","created_at")
    list_filter = ("priority","status","is_flagged")
    search_fields = ("requester__username","description","location")

@admin.register(RequestReport)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("request","reporter","created_at")
