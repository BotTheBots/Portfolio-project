from django import template
from django.templatetags.static import static

register = template.Library()


@register.filter
def todo(value):
    """True if the text still contains a [TODO] placeholder (shown highlighted on the site)."""
    return "[TODO" in str(value or "")


@register.filter
def project_image_url(project):
    """URL of the project's main visual: an admin upload, a static file, or '' if none yet."""
    if project.image_upload:
        return project.image_upload.url
    if project.image:
        return static(project.image)
    return ""
