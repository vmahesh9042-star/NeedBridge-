from django.contrib.auth import authenticate
from django.db.models import Count
from rest_framework import generics, permissions, status
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Profile, ResourceCategory, Resource, ResourceRequest, RequestReport
from .serializers import RegisterSerializer, CategorySerializer, ResourceSerializer, RequestSerializer, ReportSerializer
from .permissions import IsProviderOrVolunteer, user_role

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"message":"Account created. Please login."}, status=status.HTTP_201_CREATED)

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        user = authenticate(username=request.data.get("username"), password=request.data.get("password"))
        if not user: return Response({"detail":"Invalid username or password."}, status=400)
        token, _ = Token.objects.get_or_create(user=user)
        profile = getattr(user, "profile", None)
        return Response({"token":token.key,"user":{"id":user.id,"username":user.username,"full_name":profile.full_name if profile else user.username,"role":"admin" if user.is_staff else profile.role if profile else "requester"}})

class MeView(APIView):
    def get(self, request):
        p = getattr(request.user, "profile", None)
        return Response({"id":request.user.id,"username":request.user.username,"full_name":p.full_name if p else request.user.username,"role":user_role(request.user)})

class CategoryListView(generics.ListAPIView):
    queryset = ResourceCategory.objects.all().order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]

class SeedCategoriesView(APIView):
    permission_classes = [permissions.IsAdminUser]
    def post(self, request):
        names = ["Food","Drinking Water","Clothes","Blankets","Hygiene Kits","Other Essentials"]
        for name in names: ResourceCategory.objects.get_or_create(name=name)
        return Response({"message":"Default categories are ready."})

class ResourceListCreateView(generics.ListCreateAPIView):
    serializer_class = ResourceSerializer
    def get_queryset(self):
        qs = Resource.objects.select_related("category","provider").order_by("-created_at")
        if self.request.user.is_staff: return qs
        if self.request.method == "GET": return qs.filter(approval_status="approved")
        return qs.filter(provider=self.request.user)
    def get_permissions(self):
        if self.request.method == "GET": return [permissions.AllowAny()]
        return [IsProviderOrVolunteer()]
    def perform_create(self, serializer):
        serializer.save(provider=self.request.user, approval_status="pending")

class RequestListCreateView(generics.ListCreateAPIView):
    serializer_class = RequestSerializer
    def get_queryset(self):
        qs = ResourceRequest.objects.select_related("category","requester").order_by("-created_at")
        if self.request.user.is_staff: return qs
        return qs.filter(requester=self.request.user)
    def perform_create(self, serializer):
        obj = serializer.save(requester=self.request.user)
        similar = ResourceRequest.objects.filter(requester=self.request.user, category=obj.category, status__in=["pending","accepted"]).exclude(pk=obj.pk).exists()
        if similar: obj.is_flagged = True; obj.save(update_fields=["is_flagged"])

class RequestDetailView(generics.RetrieveAPIView):
    queryset = ResourceRequest.objects.all()
    serializer_class = RequestSerializer
    def get_queryset(self):
        if self.request.user.is_staff: return super().get_queryset()
        return super().get_queryset().filter(requester=self.request.user)

class AcceptRequestView(APIView):
    permission_classes = [IsProviderOrVolunteer]
    def post(self, request, pk):
        try: item = ResourceRequest.objects.get(pk=pk, status="pending")
        except ResourceRequest.DoesNotExist: return Response({"detail":"Request not available."}, status=404)
        item.status = "accepted"; item.save(update_fields=["status"])
        return Response({"message":"Request accepted.","status":item.status})

class RequestStatusView(APIView):
    def patch(self, request, pk):
        try: item = ResourceRequest.objects.get(pk=pk)
        except ResourceRequest.DoesNotExist: return Response({"detail":"Request not found."}, status=404)
        if not (request.user.is_staff or item.requester_id == request.user.id): return Response({"detail":"Not permitted."}, status=403)
        allowed = ["in_progress","completed","rejected"]
        new_status = request.data.get("status")
        if new_status not in allowed: return Response({"detail":"Invalid status."}, status=400)
        item.status = new_status; item.save(update_fields=["status"])
        return Response({"status":item.status})

class ReportCreateView(generics.CreateAPIView):
    serializer_class = ReportSerializer
    def perform_create(self, serializer):
        serializer.save(reporter=self.request.user)

class DashboardView(APIView):
    def get(self, request):
        return Response({"approved_resources":Resource.objects.filter(approval_status="approved").count(),"pending_resources":Resource.objects.filter(approval_status="pending").count() if request.user.is_staff else None,"my_requests":ResourceRequest.objects.filter(requester=request.user).count(),"my_resources":Resource.objects.filter(provider=request.user).count()})

class FlaggedRequestsView(generics.ListAPIView):
    serializer_class = RequestSerializer
    permission_classes = [permissions.IsAdminUser]
    queryset = ResourceRequest.objects.filter(is_flagged=True).order_by("-created_at")
