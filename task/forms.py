from django import forms
from . models import *

class TeamleaderForm(forms.ModelForm):
    class Meta:
        model=Teamleader
        fields=['name','gender','designation','contact_no']
class LoginForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=Login
        fields=['email','password']
class TeammemberForm(forms.ModelForm):
    class Meta:
        model=TeamMember
        fields=['name','gender','Date_of_birth','contact_no']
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
        fields=['task_name','description','end_date']
class Updateprogressform(forms.ModelForm):
    class Meta:
        model=Updateprogress
        fields=['update_progress']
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
    class Meta:
        model=Progress_freelace
        fields=['progress']
