from . import content


def site_info(request):
    """Makes the SITE settings (name, email, links) available in every template as `site`."""
    return {"site": content.SITE}
