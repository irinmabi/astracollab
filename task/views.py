from django.shortcuts import render,redirect,get_object_or_404
from .forms import*
from django.contrib import messages
from django.db.models import Q
# Create your views here.
def index(request):
    return render(request,'index.html')
def userindex(request):
    return render(request,'userindex.html')
def indexlogin(request):
    if request.method=='POST':
        form=LoginForm_check(request.POST)
        print(form)
        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            
            try:
                user=Login.objects.get(email=email)
                if user.password==password and user.usertype=='teamleader':
                    request.session['leader_id']=user.id
                    request.session['email']=user.email
                    return redirect('homeleader')
                elif user.password==password and user.usertype=='teammember':
                    request.session['member_id']=user.id
                    request.session['email']=user.email
                    return redirect('homemember')
                elif user.password==password and user.usertype=='public':
                    request.session['public_id']=user.id
                    request.session['email']=user.email
                    return redirect('homepublic')
                elif user.password==password and user.usertype=='freelance':
                    request.session['freelance_id']=user.id
                    request.session['email']=user.email
                    return redirect('homefreelance')
                else:
                    messages.error(request,'invalid password')
            except Login.DoesNotExist:
                messages.error(request,"user doesnot exist")
    else:
        form=LoginForm_check()
    return render(request,'indexlogin.html',{'forms':form})
    
def tregister(request):
    if request.method=='POST':
        form=TeamleaderForm(request.POST)
        form2=LoginForm(request.POST)
        if form.is_valid() and form2.is_valid():
            b=form2.save(commit=False)
            b.usertype='teamleader'
            b.save()
            a=form.save(commit=False)
            a.login_id=b
            a.save()
            return redirect('/')
    else:
        form=TeamleaderForm()
        form2=LoginForm()
    return render(request,'teamleaderregister.html',{'form':form,'form2':form2})
def mregister(request):
    if request.method=='POST':
        form1=TeammemberForm(request.POST)
        form2=LoginForm(request.POST)
        if form1.is_valid() and form2.is_valid():
            b=form2.save(commit=False)
            b.usertype='teammember'
            b.save()
            a=form1.save(commit=False)
            a.login_id=b
            a.save()
            return redirect('/')
    else:
        form1=TeammemberForm()
        form2=LoginForm()
    return render(request,'teammemberreg.html',{'form1':form1,'form2':form2})
def pregister(request):
    if request.method=='POST':
        form1=PublicForm(request.POST)
        form2=LoginForm(request.POST)
        if form1.is_valid() and form2.is_valid():
            b=form2.save(commit=False)
            b.usertype='public'
            b.save()
            a=form1.save(commit=False)
            a.login_id=b
            a.save()
            return redirect('/')
    else:
        form1=PublicForm()
        form2=LoginForm()
    return render(request,'public.html',{'form1':form1,'form2':form2})
def fregister(request):
    if request.method=='POST':
        form1=FreelanceForm(request.POST)
        form2=LoginForm(request.POST)
        if form1.is_valid() and form2.is_valid():
            b=form2.save(commit=False)
            b.usertype='freelance'
            b.save()
            a=form1.save(commit=False)
            a.login_id=b
            a.save()
            return redirect('/')
    else:
        form1=FreelanceForm()
        form2=LoginForm()
    return render(request,'freelance.html',{'form1':form1,'form2':form2})
def teamleaderview(request):
    user1=Teamleader.objects.all()
    return render(request,"tableteamleader.html",{'user1':user1})
def memberview(request):
    user2=TeamMember.objects.all()
    return render(request,"tablemember.html",{'user2':user2})
def publicview(request):
    user3=Public.objects.all()
    return render(request,"tablepublic.html",{'user3':user3})
def freelanceview(request):
    user4=Freelance.objects.all()
    return render(request,"tablefreelance.html",{'user4':user4})
def homeleader(request):
    return render(request,'homeleader.html')
def homemember(request):
    return render(request,'homemember.html')
def homepublic(request):
    return render(request,'homepublic.html')
def homefreelance(request):
    return render(request,'homefreelance.html')
def profileleader(request):
    a=request.session.get('leader_id')
    a1=get_object_or_404(Login,id=a)
    logindata=get_object_or_404(Login,id=a1.id)
    leaderdata=get_object_or_404(Teamleader,login_id=a1.id)
    if request.method=='POST':
        form=TeamleaderForm(request.POST,instance=leaderdata)
        form1=EmailUpdates(request.POST,instance=logindata)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            return redirect('homeleader')
    else:
        form=TeamleaderForm(instance=leaderdata)
        form1=EmailUpdates(instance=logindata)
    return render(request,'profileleader.html',{'form':form,'form1':form1})
def profilemember(request):
    a=request.session.get('member_id')
    a1=get_object_or_404(Login,id=a)
    logindata=get_object_or_404(Login,id=a1.id)
    memberdata=get_object_or_404(TeamMember,login_id=a1.id)
    if request.method=='POST':
        form=TeammemberForm(request.POST,instance=memberdata)
        form1=EmailUpdates(request.POST,instance=logindata)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            return redirect('homemember')
    else:
        form=TeammemberForm(instance=memberdata)
        form1=EmailUpdates(instance=logindata)
    return render(request,'profilemember.html',{'form':form,'form1':form1})
def profilepublic(request):
    a=request.session.get('public_id')
    a1=get_object_or_404(Login,id=a)
    logindata=get_object_or_404(Login,id=a1.id)
    publicdata=get_object_or_404(Public,login_id=a1.id)
    if request.method=='POST':
        form=PublicForm(request.POST,instance=publicdata)
        form1=EmailUpdates(request.POST,instance=logindata)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            return redirect('homepublic')
    else:
        form=PublicForm(instance=publicdata)
        form1=EmailUpdates(instance=logindata)
    return render(request,'profilepublic.html',{'form':form,'form1':form1})
def profilefreelance(request):
    a=request.session.get('freelance_id')
    a1=get_object_or_404(Login,id=a)
    logindata=get_object_or_404(Login,id=a1.id)
    freelancedata=get_object_or_404(Freelance,login_id=a1.id)
    if request.method=='POST':
        form=FreelanceForm(request.POST,instance=freelancedata)
        form1=EmailUpdates(request.POST,instance=logindata)
        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            return redirect('homefreelance')
    else:
        form=FreelanceForm(instance=freelancedata)
        form1=EmailUpdates(instance=logindata)
    return render(request,'profilefreelance.html',{'form':form,'form1':form1})
def leader_member(request):
    user2=TeamMember.objects.all()
    return render(request,"leader_member.html",{'user2':user2})
def task_allocate(request):
    a=request.session.get('leader_id')
    a1=get_object_or_404(Teamleader,login_id=a)
    b=request.session.get('member_id')
    b1=get_object_or_404(TeamMember,login_id=b)
    if request.method=='POST':
        form3=Taskallocateform(request.POST)
        if form3.is_valid():
            c=form3.save(commit=False)
            c.teamleader_id=a1
            c.member_id=b1
            c.save()
            return redirect('homeleader')
    else:
        form3=Taskallocateform()
    return render(request,'task_allocate.html',{'form3':form3})
def task_view(request):
    user4=Taskallocate.objects.all()
    # if user4.complete_status=='1':
    return render(request,"task_view.html",{'user4':user4})
def edit(request,id):
    a=get_object_or_404(Taskallocate,id=id)
    if request.method=='POST':
        form=Taskallocateform(request.POST,instance=a)
        if form.is_valid():
            form.save()
            return redirect('homeleader')
    else:
        form=Taskallocateform(instance=a)
    return render(request,'edit_task.html',{'form':form})
def delete(request,id):
    user=get_object_or_404(Taskallocate,id=id)
    user.delete()
    return redirect('homeleader')
def member_task(request):
    user=Taskallocate.objects.all()
    return render(request,"membertask.html",{'user':user}) 
def complete(request,id):
    user=get_object_or_404(Taskallocate,id=id)
    user.complete_status='1'
    user.save()
    return redirect('homemember')
def updateprogress(request):
    a=request.session.get('member_id')
    b=get_object_or_404(TeamMember,login_id=a)
    if request.method=='POST':
        form=Updateprogressform(request.POST)
        if form.is_valid():
            c=form.save(commit=False)
            c.member_id=b
            c.save()
            return redirect('homemember')
    else:
        form=Updateprogressform()
    return render(request,'update_progress.html',{'form':form})
def task_progress(request):
    user=Updateprogress.objects.all()
    return render(request,"taskprogress.html",{'user':user}) 
def feedback(request):
    a=request.session.get('member_id')
    b=get_object_or_404(Login,id=a)
    if request.method=='POST':
        form=Feedbackform(request.POST)
        if form.is_valid():
            c=form.save(commit=False)
            c.login_id=b
            c.save()
            return redirect('homemember')
    else:
        form=Feedbackform()
    return render(request,'feedback.html',{'form':form})
def feedback_view(request):
    user=Feedback.objects.all()
    return render(request,"feedbackview.html",{'user':user})
def editfeedback(request,id):
    a=get_object_or_404(Feedback,id=id)
    if request.method=='POST':
        form=Feedbackform(request.POST,instance=a)
        if form.is_valid():
            form.save()
            return redirect('homemember')
    else:
        form=Feedbackform(instance=a)
    return render(request,'edit_feedback.html',{'form':form})
def deletefeedback(request,id):
    user=get_object_or_404(Feedback,id=id)
    user.delete()
    return redirect('homemember')
def feedback_admin(request):
    user=Feedback.objects.all()
    return render(request,"feedbackadmin.html",{'user':user})
def freelance_search(request):
    fsearch=Freelance.objects.all()
    a=request.GET.get('search')
    if a:
        fsearch=Freelance.objects.filter(Q(name=a)|Q(area_involved=a))
    return render(request,'freelancesearch.html',{'fsearch':fsearch})
def assignworkfreelance(request,id):
    a=request.session.get('public_id')
    b=get_object_or_404(Freelance,id=id)
    if request.method=='POST':
        form=AssignworkForm(request.POST)
        if form.is_valid():
            c=form.save(commit=False)
            c.freelance_id=b
            form.save()
            return redirect('homepublic')
    else:
        form=AssignworkForm()
    return render(request,'assignwork.html',{'form':form})
def assignwork_view(request):
     user=Assignwork_freelance.objects.all()
     return render(request,"assignwork_view.html",{'user':user})
def accept(request,id):
    user=get_object_or_404(Assignwork_freelance,id=id)
    user.accept_status='1'
    user.save()
    return redirect('homefreelance') 
def reject(request,id):
    user=get_object_or_404(Assignwork_freelance,id=id)
    user.accept_status='2'
    user.save()
    return redirect('homefreelance')
def notifications(request):
    # a=get_object_or_404(Notification,id=id)
    if request.method=='POST':
        form=NotificationForm(request.POST)
        if form.is_valid():
            # c=form.save(commit=False)
           
            form.save()
            return redirect('homefreelance')
    else:
        form=NotificationForm()
    return render(request,'notification.html',{'form':form})
def notificationview(request):
    user=Notification.objects.all()
    return render(request,"notifcationview.html",{'user':user})
def progress_freelance(request,id):
    a=request.session.get('freelance_id')
    b=get_object_or_404(Freelance,login_id=a)
    c=get_object_or_404(Assignwork_freelance,id=id)
    if request.method=='POST':
        form=ProgressfreelanceForm(request.POST)
        if form.is_valid() and c.accept_status=='1':
            d=form.save(commit=False)
            d.work_id=c
            d.freelance_id=b
            d.save()
            return redirect('homefreelance')
    else:
        form=ProgressfreelanceForm()
    return render(request,'progress_freelance.html',{'form':form})
def progress_freelanceview(request):
    user=Progress_freelace.objects.all()
    return render(request,"progress_freelanceview.html",{'user':user})
