from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET

from . import content
from .forms import ContactForm
from .models import ContactMessage, Experience, Project, Skill


def published_projects():
    return Project.objects.filter(published=True)


def home(request):
    projects = published_projects()
    return render(request, "portfolio/home.html", {
        "featured": projects.filter(featured=True),
        "project_count": projects.count(),
        "tool_count": Skill.objects.count(),
    })


def about(request):
    return render(request, "portfolio/about.html", {"about": content.ABOUT, "places": content.PLACES})


def project_list(request):
    projects = published_projects()
    category = request.GET.get("category", "")
    valid = dict(Project.Category.choices)
    if category in valid:
        projects = projects.filter(category=category)
    used = published_projects().values_list("category", flat=True).distinct()
    categories = [(value, label) for value, label in Project.Category.choices if value in used]
    return render(request, "portfolio/project_list.html", {
        "projects": projects,
        "categories": categories,
        "active_category": category if category in valid else "",
    })


def project_detail(request, slug):
    project = get_object_or_404(Project.objects.prefetch_related("gallery", "skills"), slug=slug,
                                published=True)
    ordered = list(published_projects().values_list("slug", "title"))
    index = [s for s, _ in ordered].index(project.slug)
    prev_project = ordered[index - 1] if index > 0 else None
    next_project = ordered[index + 1] if index < len(ordered) - 1 else None
    gallery = list(project.gallery.all())
    return render(request, "portfolio/project_detail.html", {
        "project": project,
        "posters": [g for g in gallery if g.portrait],
        "shots": [g for g in gallery if not g.portrait],
        "prev_project": prev_project,
        "next_project": next_project,
    })


def skills(request):
    groups = []
    all_skills = Skill.objects.prefetch_related("projects")
    for value, label in Skill.Category.choices:
        items = [s for s in all_skills if s.category == value]
        if items:
            groups.append((label, items))
    return render(request, "portfolio/skills.html", {"groups": groups})


def resume(request):
    sections = []
    entries = list(Experience.objects.all())
    for value, label in Experience.Kind.choices:
        items = [e for e in entries if e.kind == value]
        if items:
            sections.append((label, items))
    return render(request, "portfolio/resume.html", {
        "sections": sections,
        "skills": Skill.objects.all(),
        "resume_projects": published_projects(),
    })


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            if not form.is_spam():
                form.save()
            messages.success(request, "Thanks! Your message was sent. I'll get back to you soon.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "portfolio/contact.html", {"form": form})


@staff_member_required
def inbox(request):
    """Logged-in admin only: messages sent through the contact form."""
    return render(request, "portfolio/inbox.html", {"messages_list": ContactMessage.objects.all()})


@require_GET
def digits_demo(request):
    """JSON for the live digit-recognition demo on the machine learning project page."""
    from .ml_demo import sample_digits
    mistakes = request.GET.get("mistakes") == "1"
    return JsonResponse(sample_digits(count=1 if mistakes else 12, mistakes_only=mistakes))
