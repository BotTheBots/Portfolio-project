"""
ALL the portfolio text lives here, so it is version-controlled and reloads on every deploy.

Edit this file, then run:   python manage.py load_portfolio
Anything containing "[TODO" is highlighted in yellow on the site so you can't miss it.
Remove every [TODO] before the mock interview.
"""

SITE = {
    "name": "Botond Vasváry",
    "short_name": "Boti Vasváry",
    "headline": "Finance & MIS student building AI tools that solve real business problems",
    "intro": (
        "I'm a Finance and Management Information Systems double major at Baylor University. "
        "This semester I built six AI projects, from a customer-service chatbot to an automated "
        "scheduling system and a machine learning model, each aimed at a concrete business problem."
    ),
    "location": "Waco, Texas",
    "email": "[TODO: your email]",
    "linkedin": "",          # e.g. https://www.linkedin.com/in/your-name
    "github": "https://github.com/BotTheBots",
    "resume_pdf": "",        # e.g. "docs/Botond_Vasvary_Resume.pdf" (put the file in static/docs/)
    "photo": "",             # e.g. "img/headshot.jpg" (put the file in static/img/)
}

ABOUT = {
    "paragraphs": [
        "I grew up in Budapest, Hungary, and came to Baylor University to study Finance and "
        "Management Information Systems. I like working where the numbers meet the technology: "
        "understanding what a business needs, then building the tool that does it.",
        "My long-term goal is to lead in the airline industry on the finance side. I'm drawn to "
        "aviation because it combines tight margins, complex operations and huge amounts of data, "
        "exactly the kind of problems AI and automation can help with.",
        "[TODO: one or two sentences in your own words: what you enjoyed most this semester, "
        "or what you're looking for next (internship, role, city).]",
    ],
    "highlights": [
        ("bi-mortarboard", "Baylor University", "B.B.A. Finance & MIS"),
        ("bi-airplane", "Aviation finance", "Long-term career focus"),
        ("bi-translate", "Languages", "[TODO: e.g. Hungarian (native), English (fluent)]"),
    ],
}

PROJECTS = [
    {
        "slug": "chatbase-chatbot",
        "title": "AI Customer-Service Chatbot",
        "icon": "bi-chat-dots",
        "category": "chatbot",
        "order": 1,
        "summary": "A no-code AI chatbot built on Chatbase that answers customer questions 24/7 "
                   "from a business's own information.",
        "business_problem": "[TODO: Which business or scenario is this bot for, and what questions "
                            "were customers asking that took up staff time?]",
        "description": "I trained a Chatbase agent on [TODO: which sources: website pages, PDFs, FAQ text] "
                       "and configured its instructions, tone and fallback behaviour so it answers "
                       "only from that material. The live bot is embedded below, so you can try it.",
        "tools_used": "Chatbase, Prompt engineering, Knowledge-base design",
        "key_features": "Answers questions from the business's own documents\n"
                        "Custom instructions for tone and scope\n"
                        "[TODO: lead capture / escalation to a human / suggested questions?]\n"
                        "Embeddable on any website",
        "role": "I designed and built the chatbot on my own: chose the training data, wrote the "
                "system instructions, and tested it against realistic customer questions.",
        "challenges": "[TODO: e.g. the bot made up answers that weren't in the source material]",
        "solution": "[TODO: e.g. tightened the instructions and added an 'I don't know, contact us' fallback]",
        "lessons_learned": "[TODO: e.g. the quality of a chatbot depends more on its data and "
                           "instructions than on the model itself.]",
        "business_impact": "",
        "image": "",
        "github_url": "",
        "demo_url": "https://www.chatbase.co/P7jDMrf8J_LzH5egw72vV/help",
        "video_embed_url": "",
        "live_embed_url": "https://www.chatbase.co/chatbot-iframe/P7jDMrf8J_LzH5egw72vV",
        "gallery": [],
    },
    {
        "slug": "n8n-handyman-scheduler",
        "title": "Automated Scheduling System for a Handyman Company",
        "icon": "bi-calendar-check",
        "category": "automation",
        "order": 2,
        "summary": "An n8n workflow, self-hosted in Docker, that takes a handyman company's job "
                   "requests and books them automatically.",
        "business_problem": "Small service companies often book jobs by phone and text, which costs "
                            "the owner hours each week and leads to double bookings and missed leads. "
                            "[TODO: adjust to your scenario.]",
        "description": "[TODO: describe the flow step by step: trigger (form / email / webhook?) → "
                       "AI step (what does it decide?) → calendar booking → confirmation to the customer.]",
        "tools_used": "n8n, Docker, [TODO: Google Calendar? Gmail? OpenAI? Google Sheets?]",
        "key_features": "Runs 24/7 in a self-hosted Docker container\n"
                        "[TODO: feature]\n[TODO: feature]\n[TODO: feature]",
        "role": "[TODO: what you built yourself]",
        "challenges": "[TODO]",
        "solution": "[TODO]",
        "lessons_learned": "[TODO]",
        "business_impact": "",
        "image": "",
        "github_url": "",
        "demo_url": "",
        "video_embed_url": "",
        "live_embed_url": "",
        "gallery": [],
    },
    {
        "slug": "langchain-agent",
        "title": "LangChain AI Agent",
        "icon": "bi-diagram-3",
        "category": "llm_agent",
        "order": 3,
        "summary": "[TODO: one sentence: an AI agent built with LangChain that does what, for whom?]",
        "business_problem": "[TODO]",
        "description": "[TODO: what tools can the agent call, and how does it decide which to use?]",
        "tools_used": "Python, LangChain, [TODO: which LLM / API? which tools?]",
        "key_features": "[TODO: feature]\n[TODO: feature]\n[TODO: feature]",
        "role": "[TODO]",
        "challenges": "[TODO]",
        "solution": "[TODO]",
        "lessons_learned": "[TODO]",
        "business_impact": "",
        "image": "",
        "github_url": "",
        "demo_url": "",
        "video_embed_url": "",
        "live_embed_url": "",
        "gallery": [],
    },
    {
        "slug": "ai-movie-trailer",
        "title": "AI-Generated Movie Trailer",
        "icon": "bi-film",
        "category": "media",
        "order": 4,
        "summary": "A complete movie trailer produced with a chain of generative AI tools, from script "
                   "to final cut.",
        "business_problem": "Video production is one of the most expensive parts of marketing. This "
                            "project tests how far generative AI can cut the cost and time of making a "
                            "short promotional video. [TODO: adjust if your angle was different.]",
        "description": "[TODO: the pipeline: which AI wrote the script, made images, generated video "
                       "clips, voice and music, and what you used to edit it together.]",
        "tools_used": "Google AI Studio, [TODO: other AI tools], [TODO: video editor]",
        "key_features": "[TODO: feature]\n[TODO: feature]\n[TODO: feature]",
        "role": "[TODO]",
        "challenges": "[TODO: e.g. keeping characters consistent between AI-generated shots]",
        "solution": "[TODO]",
        "lessons_learned": "[TODO]",
        "business_impact": "",
        "image": "",
        "github_url": "",
        "demo_url": "",
        "video_embed_url": "",   # [TODO: https://www.youtube-nocookie.com/embed/VIDEO_ID]
        "live_embed_url": "",
        "gallery": [],
    },
    {
        "slug": "machine-learning-model",
        "title": "Machine Learning Model",
        "icon": "bi-graph-up-arrow",
        "category": "ml",
        "order": 5,
        "summary": "[TODO: one sentence: a scikit-learn model that predicts what, from what data?]",
        "business_problem": "[TODO]",
        "description": "[TODO: dataset, features, which algorithms you compared, and the final model]",
        "tools_used": "Python, scikit-learn, pandas, VS Code, [TODO: matplotlib? Jupyter?]",
        "key_features": "[TODO: e.g. data cleaning pipeline]\n[TODO: e.g. compared N models]\n"
                        "[TODO: e.g. accuracy / R² of X on test data]",
        "role": "[TODO]",
        "challenges": "[TODO]",
        "solution": "[TODO]",
        "lessons_learned": "[TODO]",
        "business_impact": "",
        "image": "",
        "github_url": "",
        "demo_url": "",
        "video_embed_url": "",
        "live_embed_url": "",
        "gallery": [],
    },
    {
        "slug": "rally-pickleball-league",
        "title": "Rally: Pickleball League Manager",
        "icon": "bi-trophy",
        "category": "web",
        "order": 6,
        "summary": "A full Django web app that runs pickleball leagues and tournaments: rosters, "
                   "automatic schedules across shared courts, verified scores, standings and brackets.",
        "business_problem": "Recreational leagues are usually run on spreadsheets and group chats. "
                            "Organizers spend hours building schedules by hand, courts get double "
                            "booked, and score disputes are hard to settle. Rally replaces all of "
                            "that with one site that players join with a code.",
        "description": "Organizers create a competition with levels and divisions, and players join "
                       "with a join code or QR code. When sign-ups close, Rally builds teams and a "
                       "full season schedule, packing matches onto the available courts so no "
                       "player is double booked. Players enter scores on game day, the opposing "
                       "team confirms or disputes them, and standings and playoff brackets update "
                       "automatically.",
        "tools_used": "Python, Django, SQLite, HTML/CSS, JavaScript, WhiteNoise, Render, Git/GitHub, VS Code",
        "key_features": "Automatic round-robin and scramble scheduling across a limited number of courts\n"
                        "Join and spectator codes with QR codes, so players sign up from their phones\n"
                        "Score entry with opponent confirmation and disputes\n"
                        "Live standings and elimination brackets with automatic seeding and byes\n"
                        "Player accounts with career stats and match history\n"
                        "Security: role-based access, brute-force limits, Content Security Policy",
        "role": "I designed and built the whole application: data models, the scheduling engine, "
                "all pages and the Render deployment. [TODO: confirm, or note teammates.]",
        "challenges": "Building a schedule that fits every division onto a limited number of shared "
                      "courts without ever booking one player into two overlapping matches.",
        "solution": "I wrote a dedicated scheduling engine that rotates opponents with the circle "
                    "method, gives courts to the divisions with the most games per night, and runs "
                    "larger divisions in waves. [TODO: check this matches how you'd explain it.]",
        "lessons_learned": "[TODO: e.g. how to split a large Django project into apps, write tests, "
                           "and secure a site before putting it on the public internet.]",
        "business_impact": "",
        "image": "",
        "github_url": "https://github.com/BotTheBots/pickleball-league",
        "demo_url": "",   # [TODO: https://your-app.onrender.com]
        "video_embed_url": "",
        "live_embed_url": "",
        "gallery": [],
    },
]

# Skills: name, category, level 1-5, slugs of the projects that used it.
SKILLS = [
    ("Prompt engineering", "ai", 4, ["chatbase-chatbot", "langchain-agent", "ai-movie-trailer"]),
    ("Chatbase", "ai", 4, ["chatbase-chatbot"]),
    ("n8n workflow automation", "ai", 3, ["n8n-handyman-scheduler"]),
    ("LangChain", "ai", 3, ["langchain-agent"]),
    ("Generative media (Google AI Studio)", "ai", 3, ["ai-movie-trailer"]),
    ("Python", "programming", 4, ["langchain-agent", "machine-learning-model", "rally-pickleball-league"]),
    ("scikit-learn", "programming", 3, ["machine-learning-model"]),
    ("pandas", "programming", 3, ["machine-learning-model"]),
    ("Docker", "programming", 2, ["n8n-handyman-scheduler"]),
    ("Git & GitHub", "programming", 3, ["rally-pickleball-league"]),
    ("Django", "web", 4, ["rally-pickleball-league"]),
    ("HTML, CSS & Bootstrap", "web", 3, ["rally-pickleball-league"]),
    ("Deployment (Render)", "web", 3, ["rally-pickleball-league"]),
    # [TODO: the business skills below are guesses: check the names and levels]
    ("Financial analysis", "business", 3, []),
    ("Excel", "business", 4, []),
    ("Power BI", "business", 3, []),
    ("Business process analysis", "business", 3, ["n8n-handyman-scheduler"]),
]

# Resume entries: kind (education / work / leadership), title, organization, location, dates, bullets.
EXPERIENCE = [
    ("education", "B.B.A. in Finance and Management Information Systems", "Baylor University",
     "Waco, TX", "[TODO: Expected May 20XX]",
     "[TODO: GPA, honors, relevant coursework, e.g. Advanced Python, Corporate Finance]"),
    ("work", "[TODO: role]", "[TODO: company]", "", "[TODO: dates]",
     "[TODO: bullet]\n[TODO: bullet]"),
    ("leadership", "[TODO: club / activity]", "[TODO]", "", "[TODO: dates]",
     "[TODO: bullet]"),
]
