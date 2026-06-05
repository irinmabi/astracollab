from django.db import models

# Create your models here.
class Teamleader(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    company_id=models.ForeignKey('Company',on_delete=models.CASCADE,default=0)
    def __str__(self):
        return self.name+ ' ('+ self.designation + ')'
class Login(models.Model):
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)
    usertype=models.CharField(max_length=100)
    accept_status=models.IntegerField(default=0)
class TeamMember(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    Date_of_birth=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    company_id=models.ForeignKey('Company',on_delete=models.CASCADE, default=0)
    teamleader=models.ForeignKey('Teamleader',on_delete=models.CASCADE, default=0)
    
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Public(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Freelance(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    age=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    area_involved=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    def __str__(self):
        return self.name
class Taskallocate(models.Model):
    work=models.ForeignKey('Assignwork_teamleader',on_delete=models.CASCADE)
    task=models.ForeignKey('Work_to_task',on_delete=models.CASCADE)
    end_date=models.CharField(max_length=100)
    teamleader_id=models.ForeignKey('Teamleader',on_delete=models.CASCADE)
    member_id=models.ForeignKey('TeamMember',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
    complete_status=models.IntegerField(default=0)
    completed_at=models.DateField(null=True)
    work_upload=models.FileField(max_length=100)
    modification=models.TextField()
    
class Updateprogress(models.Model):
    update_progress=models.CharField(max_length=100)
    work_id=models.ForeignKey('Taskallocate',on_delete=models.CASCADE)
    member_id=models.ForeignKey('TeamMember',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
class Feedback(models.Model):
    feedback=models.CharField(max_length=100)
    login_id=models.ForeignKey('TeamMember',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
class Assignwork_freelance(models.Model):
    work_type=models.CharField(max_length=100)
    requirement=models.TextField()
    # login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
    freelance_id=models.ForeignKey('Freelance',on_delete=models.CASCADE)
    company_id=models.ForeignKey('Company',on_delete=models.CASCADE)
    accept_status=models.IntegerField(default=0)
    in_discription=models.TextField()
    ndays_require=models.IntegerField(default=0)
    amount=models.IntegerField(default=0)
    paccept_status=models.IntegerField(default=0)
    payment_status=models.IntegerField(default=0)
    work_upload=models.FileField(max_length=100)
    # upload_status=models.IntegerField(default=0)
    modification=models.TextField()
    def __str__(self):
        return self.work_type
class Notification(models.Model):
    # work_id=models.ForeignKey('Assignwork_company',on_delete=models.CASCADE)
    login_id=models.ForeignKey('Company',on_delete=models.CASCADE)
    notifications=models.TextField()
    current_date=models.DateField(auto_now_add=True)
class Progress_freelace(models.Model):
    work_id=models.ForeignKey('Assignwork_freelance',on_delete=models.CASCADE)
    progress=models.TextField()
    freelance_id=models.ForeignKey('Freelance',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
class Portfolio_freelance(models.Model):
    work_category=models.CharField(max_length=100)
    url=models.CharField(max_length=100)
    image=models.ImageField(upload_to='images')
    description=models.CharField(max_length=100)
    freelance_id=models.ForeignKey('Freelance',on_delete=models.CASCADE)
class Payment(models.Model):
    nameoncard=models.CharField(max_length=100)
    cardno=models.IntegerField()
    expirymonth=models.IntegerField()
    expiryyear=models.IntegerField()
    cvv=models.IntegerField()
    amount=models.IntegerField()
    login_id=models.ForeignKey('Company',on_delete=models.CASCADE)
    work_id=models.ForeignKey('Assignwork_freelance',on_delete=models.CASCADE)
class Assignwork_company(models.Model):
    work_type=models.CharField(max_length=100)
    requirement=models.TextField()
    current_date=models.DateField(auto_now_add=True)
    company_id=models.ForeignKey('Company',on_delete=models.CASCADE)
    accept_status=models.IntegerField(default=0)
    in_discription=models.TextField()
    ndays_require=models.IntegerField(default=0)
    amount=models.IntegerField(default=0)
    paccept_status=models.IntegerField(default=0)
    payment_status=models.IntegerField(default=0)
    complete_status=models.IntegerField(default=0)
    work_upload=models.FileField(max_length=100)
    modification=models.TextField()
    public_id=models.ForeignKey('Public',on_delete=models.CASCADE)
    
    def __str__(self):
        return self.work_type
class Portfolio_company(models.Model):
    work_category=models.CharField(max_length=100)
    url=models.CharField(max_length=100)
    image=models.ImageField(upload_to='images')
    description=models.CharField(max_length=100)
    company_id=models.ForeignKey('Company',on_delete=models.CASCADE)
class Progress_company(models.Model):
    work_id=models.ForeignKey('Assignwork_teamleader',on_delete=models.CASCADE)
    progress=models.TextField()
    company_id=models.ForeignKey('Company',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
class Payment_company(models.Model):
    work_id=models.ForeignKey('Assignwork_company',on_delete=models.CASCADE)
    nameoncard=models.CharField(max_length=100)
    cardno=models.IntegerField()
    expirymonth=models.IntegerField()
    expiryyear=models.IntegerField()
    cvv=models.IntegerField()
    amount=models.IntegerField()
    login_id=models.ForeignKey('Public',on_delete=models.CASCADE)
# new
class Company(models.Model):

    BUSINESS_CATEGORY_CHOICES = [
        ('IT', 'Information Technology'),
        ('FIN', 'Finance'),
        ('EDU', 'Education'),
        ('HLTH', 'Healthcare'),
        ('MAN', 'Manufacturing'),
        # Add other categories as needed
    ]
    
    Business_category = models.CharField(
        max_length=50,
        choices=BUSINESS_CATEGORY_CHOICES,
        default='IT'  # This sets the default at the model level
    )
    # Business_category=models.CharField(max_length=100)
    Business_name=models.CharField(max_length=100)
    contact_no=models.CharField(max_length=100)
    State=models.CharField(max_length=100)
    District=models.CharField(max_length=100)
    login_id=models.ForeignKey('Login',on_delete=models.CASCADE)
    cin=models.IntegerField()
    def __str__(self):
        return self.Business_name + ' ('+ self.Business_category + ')'
class Assignwork_teamleader(models.Model):
    work=models.ForeignKey('Assignwork_company',on_delete=models.CASCADE)
    leader_id=models.ForeignKey('Teamleader',on_delete=models.CASCADE)
    current_date=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return str(self.work)
class Work_to_task(models.Model):
    work=models.ForeignKey('Assignwork_teamleader',on_delete=models.CASCADE)
    leader_id=models.ForeignKey('Teamleader',on_delete=models.CASCADE)
    task_name=models.CharField(max_length=100)
    task_description=models.TextField()
    current_date=models.DateField(auto_now_add=True)
    is_allocated = models.BooleanField(default=False)
   
    def __str__(self):
        return str(self.task_name)