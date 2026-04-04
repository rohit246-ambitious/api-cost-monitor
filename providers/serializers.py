from rest_framework import serializers
from .models import Provider, UsageRecord


class ProviderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Provider
        fields = ["id", "name", "created_at"]
        read_only_fields = ["id", "created_at"]

class UsageRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsageRecord
        fields = ["provider", "date", "usage", "cost"]
