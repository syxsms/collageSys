from django.contrib import admin
from .models import (
    SiteInfo, Banner, About, HOD, Teacher,
    Staff, Student, Bus, Notice, Result, Event, SidebarLink
)

admin.site.register(SiteInfo)
admin.site.register(Banner)
admin.site.register(About)
admin.site.register(HOD)
admin.site.register(Teacher)
admin.site.register(Staff)
admin.site.register(Student)
admin.site.register(Bus)
admin.site.register(Notice)
admin.site.register(Result)
admin.site.register(Event)
admin.site.register(SidebarLink)
