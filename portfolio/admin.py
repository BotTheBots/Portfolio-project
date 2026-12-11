from django.contrib import admin

from .models import ContactMessage, Experience, Project, ProjectImage, Skill

admin.site.site_header = "Portfolio Admin"
admin.site.site_title = "Portfolio Admin"


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "order", "featured", "published", "updated")
    list_editable = ("order", "featured", "published")
    list_filter = ("category", "published")
    search_fields = ("title", "summary", "tools_used")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProjectImageInline]
    fieldsets = (
        ("Basics", {"fields": ("title", "slug", "summary", "category", "icon", "order", "featured", "published")}),
        ("The story", {"fields": ("business_problem", "description", "tools_used", "key_features", "role",
                                  "challenges", "solution", "lessons_learned", "business_impact")}),
        ("Visuals & links", {"fields": ("image", "image_upload", "github_url", "demo_url", "demo_note",
                                        "video_embed_url", "live_embed_url", "live_embed_label", "live_embed_button", "interactive_demo", "video_file", "video_poster", "documents", "prompt_examples")}),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "experience", "order")
    list_editable = ("order",)
    list_filter = ("category",)
    filter_horizontal = ("projects",)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "kind", "dates", "order")
    list_filter = ("kind",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "company", "created", "is_read")
    list_filter = ("is_read",)
    readonly_fields = ("name", "email", "company", "message", "created")
