from rest_framework import serializers
from .models import SpaceIncident

class IncidentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpaceIncident
        fields = "__all__"
