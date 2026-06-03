from django.shortcuts import render
from .models import Members
from django.http import HttpResponse
from django.template import loader
from rest_framework import viewsets,permissions
from .serializers import MemberSerializer
# Create your views here.

def members(request):
    member=Members.objects.all().values()
    context={'member':member}
    template=loader.get_template('index.html')

    return HttpResponse(template.render(context,request))

def member_details(request,id):
    memb=Members.objects.get(id=id)
    template=loader.get_template('member_details.html')
    context={'memb':memb}
    return HttpResponse(template.render(context,request))

def main_index(request):
    template=loader.get_template('main.html')
    return HttpResponse(template.render())

# django rest framework

class Memberviewset(viewsets.ModelViewSet):
    queryset = Members.objects.all().order_by('-joined')
    serializer_class = MemberSerializer
    permission_class = [permissions.AllowAny]#FOR WHAT???#
    
