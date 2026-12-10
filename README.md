# Boti Vasváry: AI Portfolio (Django)

Portfolio website for my Advanced Python final project: six AI and software projects from this
semester, each with its own detail page (business problem, tools, features, role, challenge,
lessons, visuals and links).

## Run it locally (VS Code terminal, PowerShell)

```powershell
# First time only:
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py load_portfolio
python manage.py createsuperuser      # your admin login

# Every time:
.venv\Scripts\activate
$env:DJANGO_DEBUG = "1"               # detailed error pages while developing
python manage.py runserver
```
Open http://127.0.0.1:8000. Run the tests with `python manage.py test`.

## Where things live

| What | Where |
|---|---|
| **All the text** (projects, about, skills, resume, contact info) | `portfolio/content.py`. Edit it, then `python manage.py load_portfolio` |
| Screenshots | `static/img/projects/`, referenced in `content.py` as `img/projects/file.png` |
| Headshot / resume PDF | `static/img/` and `static/docs/`, then set `photo` / `resume_pdf` in `content.py` |
| Pages (templates) | `templates/portfolio/` |
| Styling | `static/css/site.css` (Bootstrap 5 + custom theme) |
| Models | `portfolio/models.py`: `Project`, `ProjectImage`, `Skill`, `Experience`, `ContactMessage` |

Anything still containing `[TODO` is **highlighted in yellow** on the site. Clear them all before the interview.

### Pages
Home · About · Projects (with category filter) · Project detail × 6 · Skills · Resume · Contact.
**Authentication:** the admin login (`/login/`, `/admin/`) lets the owner edit projects, and
read contact-form messages at `/inbox/` (staff only).

### Embeds
- `live_embed_url`: an interactive demo shown in an iframe (used for the Chatbase chatbot).
- `video_embed_url`: a YouTube embed link, e.g. `https://www.youtube-nocookie.com/embed/VIDEO_ID`.

## Deploying to Render

1. Push to GitHub.
2. Render dashboard → **New → Blueprint** → pick this repo → **Apply**.
3. In the service's **Environment** tab set `PORTFOLIO_ADMIN_USERNAME` and `PORTFOLIO_ADMIN_PASSWORD`
   if you want to log in on the live site.

`build.sh` installs packages, collects static files, builds the database and runs `load_portfolio`.

**Database:** `db.sqlite3` is committed to the repo, so Render starts from the same database as
your PC, including your superuser account. Each deploy runs `migrate` and `load_portfolio`, which
refreshes the content from `content.py` but leaves user accounts alone. Render's free disk is
temporary, so changes made on the live site (admin edits, contact-form messages) are lost when it
restarts. Make lasting changes locally, then commit and push.
The free plan also sleeps after 15 minutes idle, so **open the site a minute before your interview**.
