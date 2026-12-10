from pathlib import Path

from django.conf import settings

from . import content


def _asset_version():
    """Changes whenever a CSS/JS file changes, so browsers never keep an old copy."""
    static = Path(settings.BASE_DIR) / "static"
    files = list(static.glob("css/*.css")) + list(static.glob("js/*.js"))
    return str(int(max((f.stat().st_mtime for f in files), default=0)))


def site_info(request):
    """Makes the SITE settings (name, email, links) available in every template as `site`."""
    return {"site": content.SITE, "asset_version": _asset_version()}
