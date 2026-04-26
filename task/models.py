from django.db import models

# Create your models here.
class Teamleader(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
class Login(models.Model):
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)
    usertype=models.CharField(max_length=100)
class TeamMember(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    Date_of_birth=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
class Public(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
class Freelance(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    age=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    area_involved=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
class Taskallocate(models.Model):
    task_name=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    end_date=models.CharField(max_length=100)
    teamleader_id=models.ForeignKey('Teamleader',on_delete=models.CASCADE)
    member_id=models.ForeignKey('TeamMember',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
    complete_status=models.IntegerField(default=0)
class Updateprogress(models.Model):
    update_progress=models.CharField(max_length=100)
    member_id=models.ForeignKey('TeamMember',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
class Feedback(models.Model):
    feedback=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
class Assignwork_freelance(models.Model):
    work_type=models.CharField(max_length=100)
    requirement=models.CharField(max_length=100)
    # login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
    freelance_id=models.ForeignKey('Freelance',on_delete=models.CASCADE)
    accept_status=models.IntegerField(default=0)
class Notification(models.Model):
    notifications=models.TextField()
    current_date=models.DateField(auto_now_add=True)
class Progress_freelace(models.Model):
    work_id=models.ForeignKey('Assignwork_freelance',on_delete=models.CASCADE)
    progress=models.TextField()
    freelance_id=models.ForeignKey('Freelance',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)