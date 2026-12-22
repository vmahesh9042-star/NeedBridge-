from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers
from .models import Profile, ResourceCategory, Resource, ResourceRequest, RequestReport
User = get_user_model()

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    full_name = serializers.CharField(max_length=120)
    phone = serializers.CharField(max_length=20)
    role = serializers.ChoiceField(choices=["requester","provider","volunteer"])
    def validate_username(self, value):
        if User.objects.filter(username=value).exists(): raise serializers.ValidationError("Username already exists.")
        return value
    def create(self, data):
        user = User.objects.create_user(username=data["username"], email=data["email"], password=data["password"])
        Profile.objects.create(user=user, full_name=data["full_name"], phone=data["phone"], role=data["role"])
        return user

class CategorySerializer(serializers.ModelSerializer):
    class Meta: model = ResourceCategory; fields = ["id","name","description"]

class ResourceSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    provider_name = serializers.CharField(source="provider.username", read_only=True)
    class Meta:
        model = Resource
        fields = ["id","title","category","category_name","description","quantity","unit","location","provider","provider_name","approval_status","created_at"]
        read_only_fields = ["provider","approval_status","created_at"]

class RequestSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    class Meta:
        model = ResourceRequest
        fields = ["id","category","category_name","description","quantity","location","priority","status","is_flagged","created_at","requester"]
        read_only_fields = ["status","is_flagged","created_at","requester"]

class ReportSerializer(serializers.ModelSerializer):
    class Meta: model = RequestReport; fields = ["id","request","reason","created_at"]; read_only_fields = ["created_at"]
