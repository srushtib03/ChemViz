from rest_framework import serializers
from .models import AnalysisRecord

class AnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisRecord
        fields = '__all__'