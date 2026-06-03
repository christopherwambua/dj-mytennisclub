from .models import Members
# from django.contrib.auth.models import Members
from rest_framework import serializers

class MemberSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Members
        fields = ['url', 'firstname','lastname','phone','joined']

