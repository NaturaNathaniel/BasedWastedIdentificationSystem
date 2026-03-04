from rest_framework import serializers
from .models import WasteScan


class WasteScanSerializer(serializers.ModelSerializer):
    class Meta:
        model = WasteScan
        fields = '__all__'
