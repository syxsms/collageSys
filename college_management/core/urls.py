from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                       # Homepage: site info, banner, about, etc.
    path('hod/', views.hod_list, name='hod_list'),           # List of Head of Departments
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('staff/', views.staff_list, name='staff_list'),
    path('students/', views.student_list, name='student_list'),
    path('buses/', views.bus_list, name='bus_list'),
    path('notices/', views.notice_list, name='notice_list'),
    path('results/', views.result_list, name='result_list'),
    path('events/', views.event_list, name='event_list'),
    path('sidebar-links/', views.sidebar_link_list, name='sidebar_link_list'),
]
