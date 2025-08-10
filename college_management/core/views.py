from django.shortcuts import render
from .models import (
    SiteInfo, Banner, About, HOD, Teacher,
    Staff, Student, Bus, Notice, Result, Event, SidebarLink
)

def home(request):
    site_info = SiteInfo.objects.first()
    banners = Banner.objects.all()
    about = About.objects.first()
    sidebar_links = SidebarLink.objects.all()
    context = {
        'site_info': site_info,
        'banners': banners,
        'about': about,
        'sidebar_links': sidebar_links,
    }
    return render(request, 'core/home.html', context)

def hod_list(request):
    hods = HOD.objects.all()
    return render(request, 'core/hod_list.html', {'hods': hods})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'core/teacher_list.html', {'teachers': teachers})

def staff_list(request):
    staff_members = Staff.objects.all()
    return render(request, 'core/staff_list.html', {'staff_members': staff_members})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

def bus_list(request):
    buses = Bus.objects.all()
    return render(request, 'core/bus_list.html', {'buses': buses})

def notice_list(request):
    notices = Notice.objects.all().order_by('-date')
    return render(request, 'core/notice_list.html', {'notices': notices})

def result_list(request):
    results = Result.objects.all()
    return render(request, 'core/result_list.html', {'results': results})

def event_list(request):
    events = Event.objects.all().order_by('-date')
    return render(request, 'core/event_list.html', {'events': events})

def sidebar_link_list(request):
    sidebar_links = SidebarLink.objects.all()
    return render(request, 'core/sidebar_link_list.html', {'sidebar_links': sidebar_links})
