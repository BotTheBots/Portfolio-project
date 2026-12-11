from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Project


class PortfolioPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("load_portfolio", verbosity=0)

    def test_all_required_pages_load(self):
        for name in ["home", "about", "project_list", "skills", "resume", "contact", "login"]:
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_every_project_has_a_detail_page_with_all_sections(self):
        self.assertEqual(Project.objects.count(), 6)
        for project in Project.objects.all():
            with self.subTest(project=project.slug):
                response = self.client.get(project.get_absolute_url())
                self.assertEqual(response.status_code, 200)
                for heading in ["The business problem", "Tools used", "Key features", "My role",
                                "What I learned", "Screenshots", "Links"]:
                    self.assertContains(response, heading)
                if project.challenges:
                    self.assertContains(response, "Biggest challenge")
                else:
                    self.assertNotContains(response, "Biggest challenge")

    def test_category_filter(self):
        response = self.client.get(reverse("project_list"), {"category": "web"})
        self.assertContains(response, "Rally")
        self.assertNotContains(response, "LangChain AI Agent")

    def test_unpublished_project_is_hidden(self):
        Project.objects.filter(slug="langchain-agent").update(published=False)
        self.assertEqual(self.client.get("/projects/langchain-agent/").status_code, 404)

    def test_contact_form_saves_message(self):
        response = self.client.post(reverse("contact"), {
            "name": "Jane Exec", "email": "jane@example.com", "company": "Acme",
            "message": "Great portfolio!"}, follow=True)
        self.assertContains(response, "Your message was sent")
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_honeypot_drops_spam(self):
        self.client.post(reverse("contact"), {
            "name": "Bot", "email": "bot@example.com", "message": "spam", "website": "x"})
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_inbox_requires_staff_login(self):
        self.assertEqual(self.client.get(reverse("inbox")).status_code, 302)
        get_user_model().objects.create_user("boti", password="pw-123456!", is_staff=True)
        self.client.login(username="boti", password="pw-123456!")
        self.assertEqual(self.client.get(reverse("inbox")).status_code, 200)

    def test_load_portfolio_is_repeatable(self):
        call_command("load_portfolio", verbosity=0)
        self.assertEqual(Project.objects.count(), 6)

    def test_rally_page_links_its_pdfs(self):
        response = self.client.get("/projects/rally-pickleball-league/")
        self.assertContains(response, "Rally_How_the_Code_Works.pdf")
        self.assertContains(response, "Rally_User_Guide.pdf")

    def test_about_page_has_journey_globe(self):
        response = self.client.get(reverse("about"))
        self.assertContains(response, 'id="places-data"')
        self.assertContains(response, "Abu Dhabi")
        self.assertContains(response, "globe.js")


    def test_digits_demo_returns_live_predictions(self):
        data = self.client.get(reverse("digits_demo")).json()
        self.assertEqual(len(data["digits"]), 12)
        self.assertEqual(len(data["digits"][0]["pixels"]), 64)
        self.assertEqual(data["test_size"], 450)
        self.assertEqual(data["correct_total"], 440)   # same result as ml1.py
        mistake = self.client.get(reverse("digits_demo"), {"mistakes": "1"}).json()["digits"][0]
        self.assertFalse(mistake["correct"])
        self.assertContains(self.client.get("/projects/machine-learning-model/"), 'id="digits-demo"')
