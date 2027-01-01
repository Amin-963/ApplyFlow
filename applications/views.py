from django.shortcuts import render
from .models import JobApplication
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect , get_object_or_404
from .forms import ApplicationForm
from django.http import HttpResponseNotAllowed
from django.db.models import Q
from django.contrib import messages
@login_required
def application_list(request):
    user = request.user
    applications = JobApplication.objects.filter(user=user).order_by("-created_at")
    applied_count = JobApplication.objects.filter(status="applied",user=user).count()
    interview_count = JobApplication.objects.filter(status="interview",user=user).count()
    rejected_count = JobApplication.objects.filter(status="rejected",user=user).count()
    offer_count = JobApplication.objects.filter(status="offer",user=user).count()
    wishlist_count = JobApplication.objects.filter(status="wishlist", user=user).count()
    search = request.GET.get("q", "")
    if search:
        applications = applications.filter(Q(company__icontains=search)|Q(position__icontains=search))
    search_status = request.GET.get("status", "")
    if search_status:
        applications = applications.filter(status=search_status)
    sort = request.GET.get("sort", "newest")
    if sort == "oldest":
        applications = applications.order_by("created_at")
    if sort == "newest":
        applications = applications.order_by("-created_at")
    if sort == "company":
        applications = applications.order_by("company")
    return render(request, "applications/user.html", {"applications": applications,
    "applied_count":applied_count,
    "interview_count":interview_count,
    "rejected_count":rejected_count,
    "offer_count":offer_count,
    "wishlist_count": wishlist_count,
    })
@login_required
def application_create(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application=form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, "Application added successfully!")
            return redirect("application_list")
    else:
        form = ApplicationForm()
    return render (request, "applications/create.html",{"form":form})
@login_required
def application_edit(request,application_id):
    application = get_object_or_404(JobApplication, id=application_id, user=request.user)

    if request.method == "POST":
        app = ApplicationForm(request.POST, instance=application)
        if app.is_valid():
            app.save()
            messages.success(request, "Application added successfully!")
            return redirect("application_list")
    else:
        app = ApplicationForm(instance=application)
    
    return render(request,"applications/edit.html",{"app":app})
@login_required
def application_delete(request,application_id):
    application = get_object_or_404(JobApplication, id=application_id, user=request.user)

    if request.method == "POST":
        application.delete()
        return redirect("application_list")
    else:
         return HttpResponseNotAllowed(["POST"])
@login_required
def application_detail(request,application_id):
    application = get_object_or_404(JobApplication, id=application_id , user = request.user)
    return render(request,"applications/detail.html",{"application":application})