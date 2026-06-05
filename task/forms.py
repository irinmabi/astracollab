from django import forms
from . models import *

class TeamleaderForm(forms.ModelForm):
    class Meta:
        model=Teamleader
        fields=['name','gender','designation','contact_no','company_id']
class LoginForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=Login
        fields=['email','password']
class TeammemberForm(forms.ModelForm):
    company_id = forms.ModelChoiceField(
        queryset=Company.objects.all(),
        empty_label="Select Company",
        required=True
    )
    
    class Meta:
        model = TeamMember
        fields = ['name', 'gender', 'Date_of_birth', 'contact_no', 'teamleader', 'company_id']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Initially set empty teamleader choices (will be populated via AJAX)
        self.fields['teamleader'].queryset = Teamleader.objects.none()
        
        # If editing an existing instance, set the initial teamleader queryset
        if 'instance' in kwargs and kwargs['instance']:
            company_id = kwargs['instance'].company_id.id
            self.fields['teamleader'].queryset = Teamleader.objects.filter(company_id=company_id)
class PublicForm(forms.ModelForm):
    class Meta:
        model=Public
        fields=['name','address','district','city','contact_no']
class FreelanceForm(forms.ModelForm):
    class Meta:
        model=Freelance
        fields=['name','gender','age','contact_no','area_involved']
class LoginForm_check(forms.Form):
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput())
class EmailUpdates(forms.ModelForm):
    class Meta:
        model=Login
        fields=['email']
class Taskallocateform(forms.ModelForm):
    class Meta:
        model=Taskallocate
        fields=['member_id','end_date']
    def __init__(self, *args, **kwargs):
        leader = kwargs.pop('leader', None)
        super(Taskallocateform, self).__init__(*args, **kwargs)
        if leader:
            self.fields['member_id'].queryset = TeamMember.objects.filter(teamleader=leader)
class Updateprogressform(forms.ModelForm):
    update_progress = forms.ChoiceField(
        choices=[
           ('not_started', 'Not Started'),
            ('planning', 'Planning Phase'),
            ('in_progress', 'In Progress'),
            ('almost_done', 'Almost Done'),
            ('completed', 'Completed'),
        ],
        widget=forms.RadioSelect,
        initial='start'
    )
    
    class Meta:
        model = Updateprogress
        fields = ['update_progress']
class Feedbackform(forms.ModelForm):
    class Meta:
        model=Feedback
        fields=['feedback']
class AssignworkForm(forms.ModelForm):
    class Meta:
        model=Assignwork_freelance
        fields=['work_type','requirement']
class NotificationForm(forms.ModelForm):
    class Meta:
        model=Notification
        fields=['notifications']
class ProgressfreelanceForm(forms.ModelForm):
    progress = forms.ChoiceField(
        choices=[
            ('not_started', 'Not Started'),
            ('planning', 'Planning Phase'),
            ('in_progress', 'In Progress'),
            ('almost_done', 'Almost Done'),
            ('completed', 'Completed'),
        ],
        widget=forms.RadioSelect(attrs={
            'class': 'progress-radio-select'
        }),
        initial='not_started',
        label='Company Progress Status'
    )
    
    class Meta:
        model = Progress_freelace
        fields = ['progress']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
class Portfolio_freelanceForm(forms.ModelForm):
    class Meta:
        model=Portfolio_freelance
        fields=['work_category','url','image','description']
class PaymentForm(forms.ModelForm):
    class Meta:
        model=Payment
        fields=['nameoncard','cardno','expirymonth','expiryyear','cvv']
class AmountForm(forms.ModelForm):
    class Meta:
        model=Assignwork_freelance
        fields=['amount']
class WorkuploadForm(forms.ModelForm):
    class Meta:
        model=Assignwork_freelance
        fields=['work_upload']
class WorkModificationForm(forms.ModelForm):
    class Meta:
        model=Assignwork_freelance
        fields=['modification']
class Portfolio_companyForm(forms.ModelForm):
    class Meta:
        model=Portfolio_company
        fields=['work_category','url','image','description']
class AssignworkcompanyForm(forms.ModelForm):
    class Meta:
        model=Assignwork_company
        fields=['work_type','requirement']

class ProgresscompanyForm(forms.ModelForm):
    progress = forms.ChoiceField(
        choices=[
            ('not_started', 'Not Started'),
            ('planning', 'Planning Phase'),
            ('in_progress', 'In Progress'),
            ('almost_done', 'Almost Done'),
            ('completed', 'Completed'),
        ],
        widget=forms.RadioSelect(attrs={
            'class': 'progress-radio-select'
        }),
        initial='not_started',
        label='Company Progress Status'
    )
    
    class Meta:
        model = Progress_company
        fields = ['progress']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # You can add additional initialization here if needed
class Payment_companyForm(forms.ModelForm):
    class Meta:
        model=Payment_company
        fields=['nameoncard','cardno','expirymonth','expiryyear','cvv']
# class Amount_companyForm(forms.ModelForm):
#     class Meta:
#         model=Assignwork_company
#         fields=['amount']
class Workupload_companyForm(forms.ModelForm):
    class Meta:
        model=Assignwork_company
        fields=['work_upload']
class C_workModificationForm(forms.ModelForm):
    class Meta:
        model=Assignwork_company
        fields=['modification']
class CompanyForm(forms.ModelForm):
    class Meta:
        model=Company
        fields=['Business_category','Business_name','contact_no','State','District','cin']
# forms.py
class Assignwork_teamleaderForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        company = kwargs.pop('company', None)  # Get company from kwargs
        super().__init__(*args, **kwargs)
        
        if company:
            # Filter team leaders by the provided company
            self.fields['leader_id'].queryset = Teamleader.objects.filter(company_id=company)
        else:
            # Default: show no leaders (or all if debugging)
            self.fields['leader_id'].queryset = Teamleader.objects.none()

    class Meta:
        model = Assignwork_teamleader
        fields = ['leader_id']
        labels = {
            'leader_id': 'Team Leader',
        }
class Workupload_memberForm(forms.ModelForm):
    class Meta:
        model=Taskallocate
        fields=['work_upload']
class M_workModificationForm(forms.ModelForm):
    class Meta:
        model=Taskallocate
        fields=['modification']
class C_invoiceform(forms.ModelForm):  
    class Meta:
        model=Assignwork_company
        fields=['in_discription','amount','ndays_require'] 
class Work_to_taskform(forms.ModelForm):  
    class Meta:
        model=Work_to_task
        fields=['task_name','task_description'] 
class F_invoiceform(forms.ModelForm):  
    class Meta:
        model=Assignwork_freelance
        fields=['in_discription','amount','ndays_require']
