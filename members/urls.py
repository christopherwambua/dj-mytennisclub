from django.urls import path
from . import views

urlpatterns=[
    path('members/',views.members,name='members'),
    path('members/details/<int:id>',views.member_details,name='details'),
    path('',views.main_index, name='main')
]