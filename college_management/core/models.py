from django.db import models

# General Site Info (Logo, Footer, etc.)
class SiteInfo(models.Model):
    site_name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='logo/')
    footer_text = models.TextField()

    def __str__(self):
        return self.site_name

# Banner Section
class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    image = models.ImageField(upload_to='banner/')

    def __str__(self):
        return self.title

# About Section
class About(models.Model):
    heading = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.heading

# Head of Department
class HOD(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='hod/')
    department = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

# Teacher
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='teachers/')
    department = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name

# Staff
class Staff(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='staff/')

    def __str__(self):
        return f"{self.name} ({self.role})"

# Student (with Bus Info)
class Student(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=50)
    department = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='students/')
    bus_number = models.CharField(max_length=20)
    arrival_time = models.TimeField()
    departure_time = models.TimeField()

    def __str__(self):
        return self.name

# Bus Info (for general bus listing)
class Bus(models.Model):
    bus_number = models.CharField(max_length=20)
    driver_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    route_description = models.TextField()

    def __str__(self):
        return self.bus_number

# Notices
class Notice(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

# Results
class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()
    grade = models.CharField(max_length=5)

    def __str__(self):
        return f"{self.student.name} - {self.subject}"

# Events
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='events/')

    def __str__(self):
        return self.title

# Sidebar (Navigation content)
class SidebarLink(models.Model):
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200)

    def __str__(self):
        return self.name
