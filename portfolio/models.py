from django.db import models
from django.urls import reverse


class Project(models.Model):
    """One portfolio project. Each one gets its own detail page with the 10 required sections."""

    class Category(models.TextChoices):
        CHATBOT = "chatbot", "Chatbot"
        AUTOMATION = "automation", "Automation / Agents"
        LLM_AGENT = "llm_agent", "LLM Agent"
        GENERATIVE_MEDIA = "media", "Generative Media"
        MACHINE_LEARNING = "ml", "Machine Learning"
        WEB_APP = "web", "Web Application"

    # 1. Title + 2. One-sentence summary
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    summary = models.CharField("one-sentence summary", max_length=250)
    category = models.CharField(max_length=20, choices=Category.choices)
    icon = models.CharField(max_length=40, default="bi-cpu",
                            help_text="Bootstrap icon class, e.g. bi-robot")

    # 3. Business problem
    business_problem = models.TextField()
    description = models.TextField(help_text="How it works, in a few sentences.")
    # 4. Tools used (comma-separated)
    tools_used = models.CharField(max_length=300, help_text="Comma-separated, e.g. Python, Django")
    # 5. Key features (one per line)
    key_features = models.TextField(help_text="One feature per line.")
    # 6. Your role / contribution
    role = models.TextField("my role / contribution")
    # 7. Biggest challenge (+ how it was solved)
    challenges = models.TextField("biggest challenge")
    solution = models.TextField("how I solved it", blank=True)
    # 8. What I learned
    lessons_learned = models.TextField("what I learned")
    business_impact = models.TextField(blank=True,
                                       help_text="Result or value for the business (numbers if you have them).")

    # 9. Screenshot or visual: a file in static/ (survives Render restarts) or an admin upload.
    image = models.CharField(max_length=200, blank=True,
                             help_text="Path inside static/, e.g. img/projects/chatbot.png")
    image_upload = models.ImageField(upload_to="projects/", blank=True)

    # 10. Links + embeds
    github_url = models.URLField("GitHub link", blank=True)
    demo_url = models.URLField("live demo link", blank=True)
    video_embed_url = models.URLField(blank=True,
                                      help_text="Embed URL, e.g. https://www.youtube-nocookie.com/embed/VIDEO_ID")
    live_embed_url = models.URLField(blank=True,
                                     help_text="An iframe-able live demo, e.g. the Chatbase chatbot URL")
    interactive_demo = models.CharField(max_length=20, blank=True, choices=[("digits", "Digit recognition")],
                                        help_text="A demo that runs on this server (machine learning project)")
    live_embed_label = models.CharField(max_length=120, blank=True,
                                        help_text='Text above the embed, e.g. "Live demo: ask it anything"')
    live_embed_button = models.CharField(max_length=40, blank=True,
                                         help_text='Hero button text, e.g. "Try it live"')
    video_file = models.CharField(max_length=200, blank=True,
                                  help_text="Self-hosted video inside static/, e.g. media/trailer/file.mp4")
    video_poster = models.CharField(max_length=200, blank=True,
                                    help_text="Cover image shown before the video plays (inside static/)")
    prompt_examples = models.JSONField(default=list, blank=True,
                                       help_text="Prompt-evolution examples (see portfolio/content.py)")
    demo_note = models.TextField(blank=True,
                                 help_text="Shown under the links, e.g. demo logins. One line per item.")
    documents = models.JSONField(default=list, blank=True,
                                 help_text='Downloadable files in static/: [["Title", "docs/file.pdf", "Short note"], ...]')

    order = models.PositiveSmallIntegerField(default=0)
    featured = models.BooleanField(default=True)
    published = models.BooleanField(default=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project_detail", args=[self.slug])

    @property
    def tools_list(self):
        return [t.strip() for t in self.tools_used.split(",") if t.strip()]

    @property
    def features_list(self):
        return [f.strip().lstrip("-• ").strip() for f in self.key_features.splitlines() if f.strip()]


class ProjectImage(models.Model):
    """Extra screenshots for a project's gallery."""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="gallery")
    image = models.CharField(max_length=200, help_text="Path inside static/")
    caption = models.CharField(max_length=200, blank=True)
    portrait = models.BooleanField(default=False, help_text="Tall image, e.g. a poster")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.project}: {self.caption or self.image}"


class Skill(models.Model):
    class Category(models.TextChoices):
        AI = "ai", "AI & Automation"
        PROGRAMMING = "programming", "Programming & Data"
        WEB = "web", "Web Development"
        BUSINESS = "business", "Business & Finance"

    name = models.CharField(max_length=80, unique=True)
    category = models.CharField(max_length=20, choices=Category.choices)
    projects = models.ManyToManyField(Project, blank=True, related_name="skills")
    experience = models.CharField(max_length=200, blank=True,
                                  help_text="Where else I used it (job, certification, coursework)")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    """Resume entries: education, work, leadership."""

    class Kind(models.TextChoices):
        EDUCATION = "education", "Education"
        WORK = "work", "Experience"
        LEADERSHIP = "leadership", "Leadership & Activities"

    kind = models.CharField(max_length=20, choices=Kind.choices)
    title = models.CharField(max_length=150)
    organization = models.CharField(max_length=150)
    location = models.CharField(max_length=100, blank=True)
    dates = models.CharField(max_length=60, help_text="e.g. Aug 2023 – May 2027")
    details = models.TextField(blank=True, help_text="One bullet per line.")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["kind", "order"]

    def __str__(self):
        return f"{self.title} – {self.organization}"

    @property
    def details_list(self):
        return [d.strip().lstrip("-• ").strip() for d in self.details.splitlines() if d.strip()]


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.CharField(max_length=120, blank=True)
    message = models.TextField(max_length=3000)
    created = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} ({self.created:%b %d})"
