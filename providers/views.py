from rest_framework.generics import ListAPIView, ListCreateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from .models import Provider, UsageRecord
from .serializers import ProviderSerializer, UsageRecordSerializer


class ProviderCreateView(ListCreateAPIView):
    serializer_class = ProviderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Provider.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class UsageListView(ListAPIView):
    serializer_class = UsageRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UsageRecord.objects.filter(provider__user=self.request.user).order_by("-date")
    
class DashboardView(APIView):
    permissions_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Total usage & cost
        total_data = UsageRecord.objects.filter(
            provider__user=user
        ).aggregate(
            total_usage=Sum("usage"),
            total_cost=Sum("cost")
        )

        # Usage per provider
        provider_data = UsageRecord.objects.filter(
            provider__user=user
        ).values("provider__name").annotate(
            usage=Sum("usage"),
            cost=Sum("cost")
        )

        return Response({
            "total_usage": total_data["total_usage"] or 0,
            "total_cost": total_data["total_cost"] or 0,
            "providers": provider_data
        })