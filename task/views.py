from django.shortcuts import render,redirect,get_object_or_404
from .forms import*
from django.contrib import messages
from django.db.models import Q
# Create your views here.
def index(request):
    a=Company.objects.all().count()
    b=Teamleader.objects.all().count()
    c=TeamMember.objects.all().count()
    d=Public.objects.all().count()
    e=Freelance.objects.all().count()
    return render(request,'index.html',{'a':a,'b':b,'c':c,'d':d,'e':e})
def userindex(request):
    return render(request,'userindex.html')
def indexlogin(request):
    if request.method=='POST':
        form=LoginForm_check(request.POST)
        print(form)
        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            if email == 'admin@gmail.com' and password == '111':
                request.session['user_id'] = 'admin'
                return redirect('index')
            try:
                user=Login.objects.get(email=email)
                if user.password==password and user.usertype=='teamleader'and user.accept_status == 1 :
                    request.session['leader_id']=user.id
                    request.session['email']=user.email
                    return redirect('homeleader')
                elif user.password==password and user.usertype=='teammember'and user.accept_status == 1 :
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
                elif user.password==password and user.usertype=='company':
                    request.session['company_id']=user.id
                    request.session['email']=user.email
                    return redirect('homecompany')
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
            return redirect('indexlogin')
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
            return redirect('indexlogin')
    else:
        form1=TeammemberForm()
        form2=LoginForm()
    return render(request,'teammemberreg.html',{'form1':form1,'form2':form2})
from django.http import JsonResponse
from .models import Teamleader

def get_team_leaders(request):
    company_id = request.GET.get('company_id')
    if company_id:
        leaders = Teamleader.objects.filter(company_id=company_id).values('id', 'name')
        return JsonResponse({'leaders': list(leaders)})
    return JsonResponse({'leaders': []})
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
            return redirect('indexlogin')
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
            return redirect('indexlogin')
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
    if 'leader_id' in request.session:
        a=request.session.get('member_id')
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
    else:
        return redirect('indexlogin')
def profilemember(request):
    if 'member_id' in request.session:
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
    else:
        return redirect('indexlogin')
def profilepublic(request):
    if 'public_id' in request.session:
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
    else:
        return redirect('indexlogin')
def profilefreelance(request):
    if 'freelance_id' in request.session:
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
    else:
        return redirect('indexlogin')
def leader_member(request):
    if 'leader_id' in request.session:
        a=request.session.get('leader_id')
        b=get_object_or_404(Teamleader,login_id=a)
        user2=TeamMember.objects.filter(teamleader=b)
        return render(request,"leader_member.html",{'user2':user2})
    else:
        return redirect('indexlogin')
def task_allocate(request,id):
    if 'leader_id' in request.session:
        a=request.session.get('leader_id')
        c=get_object_or_404(Teamleader,login_id=a)
        b=get_object_or_404(Work_to_task,id=id)
        # c=get_object_or_404(Assignwork_teamleader,id=id)
        if b.is_allocated:
            messages.warning(request, "This task is already allocated.")
            return redirect('homeleader')

        if request.method=='POST':
            form3=Taskallocateform(request.POST, leader=c)
            if form3.is_valid():
                d=form3.save(commit=False)
                d.work=b.work
                d.task=b
                d.teamleader_id=c
                d.save()
                b.is_allocated = True
                b.save()

                return redirect('homeleader')
        else:
            form3=Taskallocateform(leader=c)
        return render(request,'task_allocate.html',{'form3':form3})
    else:
        return redirect('indexlogin') 
def taskview(request,id):
    if 'leader_id' in request.session:
        user4=Taskallocate.objects.filter(member_id=id)
        return render(request,"task_view.html",{'user4':user4})
    else:
        return redirect('indexlogin') 
    


from django.db.models import Count, Avg, F, ExpressionWrapper, DurationField
from django.shortcuts import render
from .models import Taskallocate, Teamleader

def performance_dashboard(request):
    id = request.session.get('leader_id')
    leader = Teamleader.objects.get(login_id=id)

    total_tasks = (
        Taskallocate.objects.filter(teamleader_id=leader)
        .values('member_id__id')
        .annotate(total=Count('id'))
    )
    total_task_dict = {t['member_id__id']: t['total'] for t in total_tasks}

    performance_data = (
        Taskallocate.objects.filter(teamleader_id=leader, complete_status=1)
        .values('member_id__id', 'member_id__name')
        .annotate(
            avg_days=Avg(
                ExpressionWrapper(
                    F('completed_at') - F('current_date'),
                    output_field=DurationField()
                )
            ),
            task_count=Count('id')
        )
    )

    chart_data = []
    for p in performance_data:
        member_id = p['member_id__id']
        total = total_task_dict.get(member_id, 0)
        completion_rate = p['task_count'] / total if total else 0
        avg_days = p['avg_days'].days if p['avg_days'] else 0

        # Speed bonus
        if avg_days <= 2:
            speed_bonus = 1.0
        elif avg_days <= 5:
            speed_bonus = 0.7
        else:
            speed_bonus = 0.4

        score = round(completion_rate * 70 + speed_bonus * 30, 2)

        chart_data.append({
            'name': p['member_id__name'],
            'score': score,
            'tasks_completed': p['task_count'],
            'avg_days': avg_days,
        })

    return render(request, 'performance_chart.html', {
        'chart_data': chart_data
    })



def edit(request,id):
    if 'leader_id' in request.session:
        a=get_object_or_404(Taskallocate,id=id)
        if request.method=='POST':
            form=Taskallocateform(request.POST,instance=a)
            if form.is_valid():
                form.save()
                return redirect('homeleader')
        else:
            form=Taskallocateform(instance=a)
        return render(request,'edit_task.html',{'form':form})
    else:
        return redirect('indexlogin')
def delete(request,id):
    user=get_object_or_404(Taskallocate,id=id)
    user.delete()
    return redirect('homeleader')
def member_task(request):
    if 'member_id' in request.session:
        a=request.session.get('member_id')
        b=get_object_or_404(TeamMember,login_id=a)
        user=Taskallocate.objects.filter(member_id=b)
        return render(request,"membertask.html",{'user':user}) 
    else:
        return redirect('indexlogin')

from django.utils import timezone

def complete(request,id):
    user=get_object_or_404(Taskallocate,id=id)
    user.complete_status='1'
    user.completed_at = timezone.now().date()
    user.save()
    return redirect('homemember')
def updateprogress(request,id):
    if 'member_id' in request.session:
        a=request.session.get('member_id')
        b=get_object_or_404(TeamMember,login_id=a)
        d=get_object_or_404(Taskallocate,id=id)
        if request.method=='POST':
            form=Updateprogressform(request.POST)
            if form.is_valid():
                c=form.save(commit=False)
                c.member_id=b
                c.work_id=d

                c.save()
                return redirect('homemember')
        else:
            form=Updateprogressform()
        return render(request,'update_progress.html',{'form':form})
    else:
        return redirect('indexlogin')
def task_progress(request,id):
    if 'leader_id' in request.session:
        user=Updateprogress.objects.filter(work_id=id)
        return render(request,"taskprogress.html",{'user':user}) 
    else:
        return redirect('indexlogin')
def feedback(request):
    if 'member_id' in request.session:
        a=request.session.get('member_id')
        b=get_object_or_404(TeamMember,login_id=a)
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
    else:
        return redirect('indexlogin')
def feedback_view(request):
    if 'member_id' in request.session:
        a=request.session.get("member_id")
        b=get_object_or_404(TeamMember,login_id=a)
        user=Feedback.objects.filter(login_id=b)
        return render(request,"feedbackview.html",{'user':user})
    else:
        return redirect('indexlogin')
def feedback_companyview(request):
    if 'company_id' in request.session:
        # a=request.session.get("member_id")
        # b=get_object_or_404(TeamMember,login_id=a)
        user=Feedback.objects.all()
        return render(request,"feedbackcompanyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def editfeedback(request,id):
    if 'member_id' in request.session:   
        a=get_object_or_404(Feedback,id=id)
        if request.method=='POST':
            form=Feedbackform(request.POST,instance=a)
            if form.is_valid():
                form.save()
                return redirect('homemember')
        else:
            form=Feedbackform(instance=a)
        return render(request,'edit_feedback.html',{'form':form})
    else:
        return redirect('indexlogin')
def deletefeedback(request,id):
    user=get_object_or_404(Feedback,id=id)
    user.delete()
    return redirect('homemember')   
def feedback_admin(request):
    user=Feedback.objects.all()
    return render(request,"feedbackadmin.html",{'user':user})
def freelance_search(request):
    if 'public_id' in request.session:
        fsearch=Freelance.objects.all()
        a=request.GET.get('search')
        if a:
            fsearch=Freelance.objects.filter(Q(name=a)|Q(area_involved=a))
        return render(request,'freelancesearch.html',{'fsearch':fsearch})
    else:
        return redirect('indexlogin')
def assignworkfreelance(request,id):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        d=get_object_or_404(Freelance,id=id)
        if request.method=='POST':
            form=AssignworkForm(request.POST)
            if form.is_valid():
                c=form.save(commit=False)
                c.freelance_id=d
                c.company_id=b
                c.save()
                return redirect('homecompany')
        else:
            form=AssignworkForm()
        return render(request,'assignwork.html',{'form':form})
    else:
        return redirect('indexlogin')
def assignwork_view(request):
    if 'freelance_id' in request.session:
        a=request.session.get('freelance_id')
        b=get_object_or_404(Freelance,login_id=a)
        user=Assignwork_freelance.objects.filter(freelance_id=b)
        return render(request,"assignwork_view.html",{'user':user})
    else:
        return redirect('indexlogin')
def assignwork_publicview(request,id):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        user=Assignwork_freelance.objects.filter(freelance_id=id,company_id=b)
        return render(request,"assignwork_publicview.html",{'user':user})
    else:
        return redirect('indexlogin')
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
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        
        if request.method=='POST':
            form=NotificationForm(request.POST)
            if form.is_valid():
                c=form.save(commit=False)
                
                c.login_id=b
                c.save()
                return redirect('homecompany')
        else:
            form=NotificationForm()
        return render(request,'notification.html',{'form':form})
def notificationview(request):
    if 'public_id' in request.session:
        
        user=Notification.objects.all()
        return render(request,"notifcationview.html",{'user':user})
    else:
        return redirect('indexlogin')
def progress_freelance(request,id):
    if 'freelance_id' in request.session:
        a=request.session.get('freelance_id')
        b=get_object_or_404(Freelance,login_id=a)
        c=get_object_or_404(Assignwork_freelance,id=id)
        # progress is not stored
        if request.method=='POST':
            form=ProgressfreelanceForm(request.POST)
            if form.is_valid():
                d=form.save(commit=False)
                d.work_id=c
                d.freelance_id=b
                d.save()
                return redirect('homefreelance')
        else:
            form=ProgressfreelanceForm()
        return render(request,'progress_freelance.html',{'form':form})
    else:
        return redirect('indexlogin')
def progress_freelanceview(request,id):
    if 'freelance_id' in request.session:
        user=Progress_freelace.objects.filter(work_id=id)
        return render(request,"progress_freelanceview.html",{'user':user})
    else:
        return redirect('indexlogin')
def progress_freelancepublicview(request,id):
    if 'public_id' in request.session:
        user=Progress_freelace.objects.filter(work_id=id)
        return render(request,"progress_freelancepublicview.html",{'user':user})
    else:
        return redirect('indexlogin')
def portfolio_freelance(request):
    if 'freelance_id' in request.session:
        a=request.session.get('freelance_id')
        a1=get_object_or_404(Freelance,login_id=a)
        # c=get_object_or_404(Portfolio_freelance,id=id)
        if request.method=='POST':
            form=Portfolio_freelanceForm(request.POST,request.FILES)
            if form.is_valid():
                d=form.save(commit=False)
                d.freelance_id=a1
                d.save()
                return redirect('homefreelance')
        else:
            form=Portfolio_freelanceForm(request.FILES)
        return render(request,'portfoliofreelance.html',{'form':form})
    else:
        return redirect('indexlogin')
def portfolio_freelanceview(request):
    if 'freelance_id' in request.session:
        a=request.session.get('freelance_id')
        b=get_object_or_404(Freelance,login_id=a)
        user=Portfolio_freelance.objects.filter(freelance_id=b)
        return render(request,"portfoliofreelanceview.html",{'user':user})
    else:
        return redirect('indexlogin')
def editportfolio(request,id):
    if 'freelance_id' in request.session:
        a=get_object_or_404(Portfolio_freelance,id=id)
        if request.method=='POST':
            form=Portfolio_freelanceForm(request.POST,request.FILES,instance=a)
            if form.is_valid():
                form.save()
                return redirect('homefreelance')
        else:
            form=Portfolio_freelanceForm(instance=a)
        return render(request,'edit_portfolio.html',{'form':form})
    else:
        return redirect('indexlogin')
def deleteportfolio(request,id):
    user=get_object_or_404(Portfolio_freelance,id=id)
    user.delete()
    return redirect('homefreelance')
def delete_progressfreelance(request,id):
    user=get_object_or_404(Progress_freelace,id=id)
    user.delete()
    return redirect('homefreelance')
def portfolio_publicview(request):
    if 'public_id' in request.session:
        user=Portfolio_freelance.objects.all()
        return render(request,"portfolio_publicview.html",{'user':user})
    else:
        return redirect('indexlogin')
def payment(request,id):
    if 'public_id' in request.session:
        return render(request,'payment.html')
    else:
        return redirect('indexlogin')
def amount(request,id):
    if 'freelance_id' in request.session:
        b=get_object_or_404(Assignwork_freelance,id=id)
        if request.method=='POST':
            form=AmountForm(request.POST,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homefreelance')
        else:
            form=AmountForm(instance=b)
        return render(request,'amount.html',{'form':form})
    else:
        return redirect('indexlogin')
def makepayment(request,id,amount):
    if 'company_id' in request.session:
        user=request.session.get('company_id')
        logid = get_object_or_404(Company,login_id = user)
        a=get_object_or_404(Assignwork_freelance,id=id)
        if request.method=='POST':
            form=PaymentForm(request.POST)
            print(form)
            if form.is_valid():
                c=form.save(commit=False)
                c.login_id=logid
                c.amount=amount
                c.work_id=a
                c.save()
                a.payment_status=1
                a.save()
                return redirect('homecompany')
        else:
            form=PaymentForm()
        return render(request,'payment.html',{'form':form})
    else:
        return redirect('indexlogin')
def workupload(request,id):
    if 'freelance_id' in request.session:
        b=get_object_or_404(Assignwork_freelance,id=id)
        if request.method=='POST':
            form=WorkuploadForm(request.POST,request.FILES,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homefreelance')
        else:
            form=WorkuploadForm(request.FILES, instance=b)
        return render(request,'Workupload.html',{'form':form})
    else:
        return redirect('indexlogin')
def upload_workview(request,id):
    if 'public_id' in request.session:
        user=Assignwork_freelance.objects.filter(id=id)
        return render(request,"uploadworkview.html",{'user':user})
    else:
        return redirect('indexlogin')
def upload_workfreelanceview(request,id):
    if 'freelance_id' in request.session:
        user=Assignwork_freelance.objects.filter(id=id)
        return render(request,"uploadworkfreelanceview.html",{'user':user})
    else:
        return redirect('indexlogin')
def workmodification(request,id):
    if 'public_id' in request.session:
        b=get_object_or_404(Assignwork_freelance,id=id)
        if request.method=='POST':
            form=WorkModificationForm(request.POST,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homecompany')
        else:
            form=WorkModificationForm(instance=b)
        return render(request,'Workmodification.html',{'form':form})
    else:
        return redirect('indexlogin')
def workmodificationview(request,id):
    if 'freelance_id' in request.session:
        user=Assignwork_freelance.objects.filter(id=id)
        return render(request,"workmodificationview.html",{'user':user})
    else:
        return redirect('indexlogin')
#new
def portfolio_company(request):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        a1=get_object_or_404(Company,login_id=a)
        # c=get_object_or_404(Portfolio_freelance,id=id)
        if request.method=='POST':
            form=Portfolio_companyForm(request.POST,request.FILES)
            if form.is_valid():
                d=form.save(commit=False)
                d.company_id=a1
                d.save()
                return redirect('homecompany')
        else:
            form=Portfolio_companyForm()
        return render(request,'portfoliocompany.html',{'form':form})
    else:
        return redirect('indexlogin')
def portfolio_companyview(request):
    if 'company_id' in request.session:
        user=Portfolio_company.objects.all()
        return render(request,"portfoliocompanyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def editcompanyportfolio(request,id):
    if 'company_id' in request.session:
        a=get_object_or_404(Portfolio_company,id=id)
        if request.method=='POST':
            form=Portfolio_companyForm(request.POST,request.FILES,instance=a)
            if form.is_valid():
                form.save()
                return redirect('homecompany')
        else:
            form=Portfolio_companyForm(instance=a)
        return render(request,'editcportfolio.html',{'form':form})
    else:
        return redirect('indexlogin')
def deletecompanyportfolio(request,id):
    user=get_object_or_404(Portfolio_company,id=id)
    user.delete()
    return redirect('homecompany')
def cportfolio_publicview(request):
    if 'public_id' in request.session:
        user=Portfolio_company.objects.all()
        return render(request,"cportfolio_publicview.html",{'user':user})
    else:
        return redirect('indexlogin')
from django.http import FileResponse

def download_file(request, filename):
    file_path = f'media/{filename}'
    return FileResponse(open(file_path, 'rb'), as_attachment=True, filename=filename)
def company_search(request):
    if 'public_id' in request.session:
        csearch=Company.objects.all()
        a=request.GET.get('search')
        if a:
            csearch=Company.objects.filter(Q(Business_name=a)|Q(Business_category=a))
        return render(request,'companysearch.html',{'csearch':csearch})
    else:
        return redirect('indexlogin')
def assignworkcompany(request,id):
    if 'public_id' in request.session:
        a=request.session.get('public_id')
        b=get_object_or_404(Public,login_id=a)
        d=get_object_or_404(Company,id=id)
        if request.method=='POST':
            form=AssignworkcompanyForm(request.POST)
            if form.is_valid():
                c=form.save(commit=False)
                c.company_id=d
                c.public_id=b
                c.save()
               
                return redirect('homepublic')
        else:
            form=AssignworkcompanyForm()
        return render(request,'assignwork_company.html',{'form':form})
    else:
        return redirect('indexlogin')
def cassignwork_view(request,id):
    if 'public_id' in request.session:
        a=request.session.get('public_id')
        b=get_object_or_404(Public,login_id=a)
        user=Assignwork_company.objects.filter(company_id=id, public_id=b)
        return render(request,"cassignedwork_publicview.html",{'user':user})
    else:
        return redirect('indexlogin')
def assignworkcompanyview(request):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        user=Assignwork_company.objects.filter(company_id=b)
        return render(request,"assignedwork_companyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def c_accept(request,id):
    user=get_object_or_404(Assignwork_company,id=id)
    user.accept_status='1'
    user.save()
    return redirect('homecompany') 
def c_reject(request,id):
    user=get_object_or_404(Assignwork_company,id=id)
    user.accept_status='2'
    user.save()
    return redirect('homecompany')
def progress_company(request,id):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        c=get_object_or_404(Assignwork_teamleader,id=id)
        if request.method=='POST':
            form=ProgresscompanyForm(request.POST)
            if form.is_valid():
                d=form.save(commit=False)
                d.work_id=c
                d.company_id=b
                d.save()
                return redirect('homeleader')
        else:
            form=ProgresscompanyForm()
        return render(request,'progress_company.html',{'form':form})
    else:
        return redirect('indexlogin')
def progress_companyview(request,id):
    if 'company_id' in request.session:
        c=get_object_or_404(Assignwork_teamleader,work=id)
        user=Progress_company.objects.filter(work_id=c)
        return render(request,"progress_companyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def progress_leaderview(request,id):
    if 'leader_id' in request.session:
        user=Progress_company.objects.filter(work_id=id)
        return render(request,"progress_leaderview.html",{'user':user})
    else:
        return redirect('indexlogin')
def delete_progresscompany(request,id):
    user=get_object_or_404(Progress_company,id=id)
    user.delete()
    return redirect('homecompany')
def progress_companypublicview(request,id):
    if 'public_id' in request.session:
        c=get_object_or_404(Assignwork_teamleader,work=id)
        user=Progress_company.objects.filter(work_id=c)
        return render(request,"progress_companypublicview.html",{'user':user})
    else:
        return redirect('indexlogin')
# def amount_company(request,id):
#     if 'company_id' in request.session:
#         b=get_object_or_404(Assignwork_company,id=id)
#         if request.method=='POST':
#             form=Amount_companyForm(request.POST,instance=b)
#             if form.is_valid():
#                 form.save()
#                 return redirect('homecompany')
#         else:
#             form=Amount_companyForm(instance=b)
#         return render(request,'amount_c.html',{'form':form})
#     else:
#         return redirect('indexlogin')
def cpayment(request,id):
    if 'public_id' in request.session:
        return render(request,'payment_company.html')
    else:
        return redirect('indexlogin')
def paymentcompany(request,id,amount):
    if 'public_id' in request.session:
        user=request.session.get('public_id')
        logid = get_object_or_404(Public,login_id = user)
        a=get_object_or_404(Assignwork_company,id=id)
        if request.method=='POST':
            form=Payment_companyForm(request.POST)
            print(form)
            if form.is_valid():
                c=form.save(commit=False)
                c.login_id=logid
                c.amount=amount
                c.work_id=a
                c.save()
                a.payment_status=1
                a.save()
                return redirect('homepublic')
        else:
            form=Payment_companyForm()
        return render(request,'payment_company.html',{'form':form})
    else:
        return redirect('indexlogin')

def c_complete(request, id):
    assignwork_tl = get_object_or_404(Assignwork_teamleader, id=id)
    assignwork_company = assignwork_tl.work
    assignwork_company.complete_status = 1  
    assignwork_company.save() 
    return redirect('homeleader')
def c_workupload(request, id):
    if 'leader_id' in request.session:
        teamleader_assignment = get_object_or_404(Assignwork_teamleader, id=id)
        b = teamleader_assignment.work
        if request.method == 'POST':
            form = Workupload_companyForm(request.POST, request.FILES, instance=b)
            if form.is_valid():
                form.save()
                return redirect('homeleader')
        else:
            form = Workupload_companyForm(instance=b)
        return render(request, 'cworkupload.html', {'form': form})
    else:
        return redirect('indexlogin')
def c_upload_workview(request,id):
    if 'public_id' in request.session:
        user=Assignwork_company.objects.filter(id=id)
        return render(request,"c_uploadworkview.html",{'user':user})
    else:
        return redirect('indexlogin')
def upload_workcompanyview(request,id):
    if 'company_id' in request.session:
        user=Assignwork_company.objects.filter(id=id)
        return render(request,"uploadworkcompanyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def c_workmodification(request,id):
    if 'public_id' in request.session:
        b=get_object_or_404(Assignwork_company,id=id)
        if request.method=='POST':
            form=C_workModificationForm(request.POST,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homepublic')
        else:
            form=C_workModificationForm(instance=b)
        return render(request,'cworkmodification.html',{'form':form})
    else:
        return redirect('indexlogin')
def c_workmodificationview(request,id):
    if 'company_id' in request.session:
        user=Assignwork_company.objects.filter(id=id)
        return render(request,"cworkmodificationview.html",{'user':user})
    else:
        return redirect('indexlogin')
def logout(request):
    request.session.flush()
    return redirect('indexlogin')
# new
def cregister(request):
    if request.method=='POST':
        form=CompanyForm(request.POST)
        form2=LoginForm(request.POST)
        if form.is_valid() and form2.is_valid():
            b=form2.save(commit=False)
            b.usertype='company'
            b.save()
            a=form.save(commit=False)
            a.login_id=b
            a.save()
            return redirect('indexlogin')
    else:
        form=CompanyForm()
        form2=LoginForm()
    return render(request,'companyregister.html',{'form':form,'form2':form2})
def companyview(request):
    user1=Company.objects.all()
    return render(request,"tablecompany.html",{'user1':user1})
def homecompany(request):
    return render(request,'homecompany.html')
def profilecompany(request):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        a1=get_object_or_404(Login,id=a)
        logindata=get_object_or_404(Login,id=a1.id)
        companydata=get_object_or_404(Company,login_id=a1.id)
        if request.method=='POST':
            form=CompanyForm(request.POST,instance=companydata)
            form1=EmailUpdates(request.POST,instance=logindata)
            if form.is_valid() and form1.is_valid():
                form.save()
                form1.save()
                return redirect('homecompany')
        else:
            form=CompanyForm(instance=companydata)
            form1=EmailUpdates(instance=logindata)
        return render(request,'profilecompany.html',{'form':form,'form1':form1})
    else:
        return redirect('indexlogin')

def company_me(request):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        user=TeamMember.objects.filter(company_id=b)
        return render(request,"company_m.html",{'user':user})
    else:
        return redirect('indexlogin')
def company_te(request):
    if 'company_id' in request.session:
        a=request.session.get('company_id')
        b=get_object_or_404(Company,login_id=a)
        user=Teamleader.objects.filter(company_id=b)
        return render(request,"company_t.html",{'user':user})
    else:
        return redirect('indexlogin')
def accept_c(request,id):
    user=get_object_or_404(Login,id=id)
    user.accept_status='1'
    user.save()
    return redirect('homecompany') 
def reject_c(request,id):
    user=get_object_or_404(Login,id=id)
    user.accept_status='2'
    user.save()
    return redirect('homecompany')
def companytaskview(request,id):
    if 'company_id' in request.session:
        user4=Taskallocate.objects.filter(member_id=id)
        return render(request,"companytask_view.html",{'user4':user4})
    else:
        return redirect('indexlogin')
def admin_companydelete(request,id):
    user=get_object_or_404(Company,id=id)
    user.delete()
    return redirect('index')
# views.py
def company_teamleaderview(request, id):
    if 'company_id' in request.session:
        company_id = request.session['company_id']
        company = get_object_or_404(Company, login_id=company_id)
        
        work_assignment = get_object_or_404(Assignwork_company, id=id)
        
        if request.method == 'POST':
            form = Assignwork_teamleaderForm(request.POST, company=company)
            if form.is_valid():
                assignment = form.save(commit=False)
                assignment.work = work_assignment
                assignment.save()
                return redirect('homecompany')
        else:
            form = Assignwork_teamleaderForm(company=company)  # Pass company to filter leaders
            
        return render(request, 'companyteamleaderview.html', {'form': form})
    else:
        return redirect('indexlogin')
def task_leaderview(request):
    if 'leader_id' in request.session:
        a=request.session.get('leader_id')
        b=get_object_or_404(Teamleader,login_id=a)
        user=Assignwork_teamleader.objects.filter(leader_id=b)
        return render(request,"taskleaderview.html",{'user':user})
    else:
        return redirect('indexlogin')
def task_companyview(request,id):
    if 'company_id' in request.session:
        user=Assignwork_teamleader.objects.filter(work=id)
        return render(request,"taskcompanyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def m_workupload(request,id):
    if 'member_id' in request.session:
        b=get_object_or_404(Taskallocate,id=id)
        if request.method=='POST':
            form=Workupload_memberForm(request.POST,request.FILES,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homemember')
        else:
            form=Workupload_memberForm(request.FILES, instance=b)
        return render(request,'mworkupload.html',{'form':form})
    else:
        return redirect('indexlogin')
def m_upload_workview(request,id):
    if 'leader_id' in request.session:
        user=Taskallocate.objects.filter(id=id)
        return render(request,"m_uploadworkview.html",{'user':user})
    else:
        return redirect('indexlogin')
def upload_workmemberview(request,id):
    if 'member_id' in request.session:
        user=Taskallocate.objects.filter(id=id)
        return render(request,"uploadworkmemberview.html",{'user':user})
    else:
        return redirect('indexlogin')
def m_workmodification(request,id):
    if 'leader_id' in request.session:
        b=get_object_or_404(Taskallocate,id=id)
        if request.method=='POST':
            form=M_workModificationForm(request.POST,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homeleader')
        else:
            form=M_workModificationForm(instance=b)
        return render(request,'mworkmodification.html',{'form':form})
    else:
        return redirect('indexlogin')
def m_workmodificationview(request,id):
    if 'member_id' in request.session:
        user=Taskallocate.objects.filter(id=id)
        return render(request,"mworkmodificationview.html",{'user':user})
    else:
        return redirect('indexlogin')
def t_upload_workview(request,id):
    if 'public_id' in request.session:
        user=Assignwork_company.objects.filter(id=id)
        return render(request,"t_uploadworkview.html",{'user':user})
    else:
        return redirect('indexlogin')
def upload_workcompanyview(request,id):
    if 'company_id' in request.session:
        user=Assignwork_company.objects.filter(id=id)
        return render(request,"uploadworkcompanyview.html",{'user':user})
    else:
        return redirect('indexlogin')
def c_invoice(request,id):
    if 'company_id' in request.session:
        b=get_object_or_404(Assignwork_company,id=id)
        if request.method=='POST':
            form=C_invoiceform(request.POST,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homecompany')
        else:
            form=C_invoiceform(instance=b)
        return render(request,'cinvoice.html',{'form':form})
    else:
        return redirect('indexlogin')
def worktotask(request, id):
    if 'leader_id' in request.session:
        leader = get_object_or_404(Teamleader, login_id=request.session.get('leader_id'))
        assignwork = get_object_or_404(Assignwork_teamleader, id=id)
        
        if request.method == 'POST':
            form = Work_to_taskform(request.POST)
            if form.is_valid():
                
                work_to_task = form.save(commit=False)
                work_to_task.work = assignwork
                work_to_task.leader_id = leader
                work_to_task.save()
                return redirect('homeleader')
        else:
            
            form = Work_to_taskform(initial={
                'work': assignwork,
                'leader_id': leader
            })
        return render(request, 'work_totask.html', {'form': form})
    else:
        return redirect('indexlogin')
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from io import BytesIO
from .models import Assignwork_company
from datetime import timedelta 
def download_invoice_pdf(request, id):
    # Get the invoice object
    try:
        invoice = Assignwork_company.objects.get(id=id)
    except Assignwork_company.DoesNotExist:
        return HttpResponse("Invoice not found", status=404)

    # Prepare context data
    context = {
        'invoice': invoice,
        'company': invoice.company_id,  # Assuming Company model has name field
        'public': invoice.public_id,   # Assuming Public model has name field
        'current_date': invoice.current_date,
        'description': invoice.in_discription,
        'amount': invoice.amount,
        'ndays_require': invoice.ndays_require,
        'work_type': invoice.work_type,
        'requirement': invoice.requirement,
    
        # 'due_date': invoice.current_date + timedelta(days=30),  # Example: 30 days from invoice date
        # 'rate': invoice.amount / invoice.ndays_require if invoice.ndays_require else 0,
    
        # Add any other fields you want to display
    }

    # Render template
    template = get_template('c_invoiceview.html')
    html = template.render(context)

    # Create PDF
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)

    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="invoice_{invoice.id}.pdf"'
        return response

    return HttpResponse("Error generating PDF", status=500)
def paccept(request,id):
    user=get_object_or_404(Assignwork_company,id=id)
    user.paccept_status='1'
    user.save()
    return redirect('homepublic') 
def preject(request,id):
    user=get_object_or_404(Assignwork_company,id=id)
    user.paccept_status='2'
    user.save()
    return redirect('homepublic')
def f_invoice(request,id):
    if 'freelance_id' in request.session:
        b=get_object_or_404(Assignwork_freelance,id=id)
        if request.method=='POST':
            form=F_invoiceform(request.POST,instance=b)
            if form.is_valid():
                form.save()
                return redirect('homefreelance')
        else:
            form=F_invoiceform(instance=b)
        return render(request,'finvoice.html',{'form':form})
    else:
        return redirect('indexlogin')
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from io import BytesIO
from .models import Assignwork_freelance
from datetime import timedelta

def download_freelance_invoice_pdf(request, id):
    # Get the invoice object
    try:
        invoice = Assignwork_freelance.objects.get(id=id)
    except Assignwork_freelance.DoesNotExist:
        return HttpResponse("Invoice not found", status=404)

    # Prepare context data
    context = {
        'invoice': invoice,
        'company': invoice.company_id,      # Assuming Company model has name field
        'freelancer': invoice.freelance_id, # Assuming Freelance model has name field
        'current_date': invoice.current_date,
        'description': invoice.in_discription,
        'amount': invoice.amount,
        'ndays_require': invoice.ndays_require,
        'work_type': invoice.work_type,
        'requirement': invoice.requirement,
        # 'due_date': invoice.current_date + timedelta(days=invoice.ndays_require),
        # 'rate': invoice.amount / invoice.ndays_require if invoice.ndays_require else 0,
        # Add any other fields you want to display
    }

    # Render template
    template = get_template('f_invoiceview.html')  # You'll need to create this template
    html = template.render(context)

    # Create PDF
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)

    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="freelance_invoice_{invoice.id}.pdf"'
        return response

    return HttpResponse("Error generating PDF", status=500)
def caccept(request,id):
    user=get_object_or_404(Assignwork_freelance,id=id)
    user.paccept_status='1'
    user.save()
    return redirect('homecompany') 
def creject(request,id):
    user=get_object_or_404(Assignwork_freelance,id=id)
    user.paccept_status='2'
    user.save()
    return redirect('homecompany')
def work_totaskview(request,id):
    if 'leader_id' in request.session:
        user=Work_to_task.objects.filter(work=id)
        return render(request,"worktotaskview.html",{'user':user})
    else:
        return redirect('indexlogin')
