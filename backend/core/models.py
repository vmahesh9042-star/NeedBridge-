from django.conf import settings
from django.db import models

class Profile(models.Model):
    ROLE_CHOICES = [("requester","Requester"),("provider","Provider"),("volunteer","Volunteer"),("admin","Admin")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="requester")
    is_phone_verified = models.BooleanField(default=False)
    def __str__(self): return f"{self.full_name} ({self.role})"

class ResourceCategory(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True)
    def __str__(self): return self.name

class Resource(models.Model):
    APPROVAL_CHOICES = [("pending","Pending"),("approved","Approved"),("rejected","Rejected")]
    title = models.CharField(max_length=150)
    category = models.ForeignKey(ResourceCategory, on_delete=models.PROTECT, related_name="resources")
    description = models.TextField(blank=True)
    quantity = models.PositiveIntegerField()
    unit = models.CharField(max_length=40)
    location = models.CharField(max_length=255)
    provider = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="resources")
    approval_status = models.CharField(max_length=15, choices=APPROVAL_CHOICES, default="pending")
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="approved_resources")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

class ResourceRequest(models.Model):
    PRIORITY_CHOICES = [("medium","Medium"),("high","High"),("critical","Critical")]
    STATUS_CHOICES = [("pending","Pending"),("matched","Matched"),("accepted","Accepted"),("in_progress","In progress"),("completed","Completed"),("rejected","Rejected")]
    requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="resource_requests")
    category = models.ForeignKey(ResourceCategory, on_delete=models.PROTECT)
    description = models.TextField()
    quantity = models.PositiveIntegerField()
    location = models.CharField(max_length=255)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default="medium")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="pending")
    is_flagged = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Request #{self.pk} - {self.description[:40]}"

class RequestReport(models.Model):
    request = models.ForeignKey(ResourceRequest, on_delete=models.CASCADE, related_name="reports")
    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Report #{self.pk}"
