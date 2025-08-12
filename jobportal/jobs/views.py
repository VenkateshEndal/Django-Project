from django.shortcuts import render, redirect, get_object_or_404
from .models import Job, Application
from .forms import JobForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home(request):
    jobs = Job.objects.all().order_by('-posted_on')
    return render(request, 'jobs/home.html', {'jobs': jobs})

@login_required
def post_job(request):
    if request.user.user_type != 'employer':
        messages.error(request, 'Only employers can post jobs.')
        return redirect('home')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            messages.success(request, 'Job posted successfully.')
            return redirect('home')
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'jobs/job_detail.html', {'job': job})

@login_required
def apply_job(request, job_id):
    if request.user.user_type != 'jobseeker':
        messages.error(request, 'Only job seekers can apply.')
        return redirect('home')
    job = get_object_or_404(Job, id=job_id)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.info(request, 'You have already applied to this job.')
        return redirect('job_detail', job_id=job.id)
    Application.objects.create(job=job, applicant=request.user)
    messages.success(request, 'Applied successfully.')
    return redirect('job_detail', job_id=job.id)

@login_required
def applicants_list(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.user != job.posted_by:
        messages.error(request, 'Not authorized.')
        return redirect('home')
    applicants = job.applications.select_related('applicant').all()
    return render(request, 'jobs/applicants_list.html', {'job': job, 'applicants': applicants})
