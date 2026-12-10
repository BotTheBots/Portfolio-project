"""Load (or refresh) all portfolio content from portfolio/content.py.

    python manage.py load_portfolio

Safe to run any number of times: projects are matched by slug and updated in place.
Skills and resume entries are replaced so the database always mirrors content.py.
"""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from portfolio import content
from portfolio.models import Experience, Project, ProjectImage, Skill


class Command(BaseCommand):
    help = "Load portfolio projects, skills and resume entries from portfolio/content.py"

    @transaction.atomic
    def handle(self, *args, **options):
        slugs = []
        for data in content.PROJECTS:
            data = dict(data)
            gallery = data.pop("gallery", [])
            slug = data.pop("slug")
            project, created = Project.objects.update_or_create(slug=slug, defaults=data)
            project.gallery.all().delete()
            for i, item in enumerate(gallery):
                path, caption = item[0], item[1]
                portrait = len(item) > 2 and item[2] == "portrait"
                ProjectImage.objects.create(project=project, image=path, caption=caption,
                                            portrait=portrait, order=i)
            slugs.append(slug)
            self.stdout.write(f"{'Created' if created else 'Updated'} project: {project.title}")
        # Projects removed from content.py are unpublished (not deleted).
        Project.objects.exclude(slug__in=slugs).update(published=False)

        Skill.objects.all().delete()
        for i, (name, category, project_slugs, experience) in enumerate(content.SKILLS):
            skill = Skill.objects.create(name=name, category=category, experience=experience, order=i)
            skill.projects.set(Project.objects.filter(slug__in=project_slugs))

        Experience.objects.all().delete()
        for i, (kind, title, org, location, dates, details) in enumerate(content.EXPERIENCE):
            Experience.objects.create(kind=kind, title=title, organization=org, location=location,
                                      dates=dates, details=details, order=i)

        self.stdout.write(self.style.SUCCESS(
            f"Loaded {len(slugs)} projects, {len(content.SKILLS)} skills, "
            f"{len(content.EXPERIENCE)} resume entries."))

        self._ensure_admin()

    def _ensure_admin(self):
        """On Render (fresh database each deploy) create the admin from env vars, if they're set."""
        username = os.environ.get("PORTFOLIO_ADMIN_USERNAME")
        password = os.environ.get("PORTFOLIO_ADMIN_PASSWORD")
        if not (username and password):
            return
        User = get_user_model()
        user, _ = User.objects.get_or_create(username=username)
        user.is_staff = user.is_superuser = True
        user.set_password(password)
        user.save()
        self.stdout.write(f"Admin account ready: {username}")
