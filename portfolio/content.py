"""
ALL the portfolio text lives here, so it is version-controlled and reloads on every deploy.

Edit this file, then run:   python manage.py load_portfolio
Anything containing "[TODO" is highlighted in yellow on the site so you can't miss it.
Remove every [TODO] before the mock interview.
"""

SITE = {
    "name": "Botond Vasvary",
    "full_name": "Botond M. Vasvary",
    "short_name": "Botond Vasvary",
    "headline": "Finance & MIS student building AI tools that solve real business problems",
    "intro": (
        "I'm a Finance and Management Information Systems double major at Baylor University (4.0 GPA). "
        "This semester I built six AI projects, from a customer-service chatbot to an automated "
        "scheduling system and a machine learning model, each aimed at a concrete business problem."
    ),
    "location": "Waco, Texas",
    "email": "Botond.vasvary@gmail.com",
    "linkedin": "https://www.linkedin.com/in/botond-vasvary/",
    "github": "https://github.com/BotTheBots",
    "resume_pdf": "",        # e.g. "docs/Botond_Vasvary_Resume.pdf" (put the file in static/docs/)
    # Career profile shown at the top of the Resume page (merged from my BA and Finance resumes).
    "profile": (
        "Finance and Management Information Systems student at Baylor University with a 4.0 GPA and "
        "experience in financial due diligence, operational analysis, and leading data-driven research "
        "operations. Proven ability to analyze complex information, document and improve processes, and "
        "turn data into actionable insights for decision-makers. Skilled in Excel, SQL, and Python, with "
        "interests in corporate finance, business analysis, and technology solutions."
    ),
    "photo": "img/headshot.jpg",
}

ABOUT = {
    "paragraphs": [
        "I'm a Finance and Management Information Systems double major at Baylor University with a "
        "4.0 GPA. I like working where the numbers meet the technology: understanding what a business "
        "needs, then building the tool that does it.",
        "As Lead Undergraduate Research Assistant at Baylor, I lead a team of 8 researchers running "
        "about 15 studies a week, writing the procedures and quality checks that keep the data "
        "consistent. Before that, as a summer intern at I-CELL in Budapest, I reviewed financial, legal "
        "and operational due diligence materials for a cross-border acquisition.",
        "Throughout this semester, I have gained a deeper understanding of the fundamental principles "
        "behind artificial intelligence, including how various AI systems and models operate and their "
        "practical applications. Through hands-on learning, I had the opportunity to apply these concepts "
        "and develop several engaging projects, which are showcased throughout this website.",
        "Looking ahead, my ultimate career goal is to work for a global organization, particularly within "
        "the aviation industry, where I can pursue my passion for international business and cross-cultural "
        "collaboration. I hope to leverage my academic background in Management Information Systems (MIS) "
        "and Finance to bridge the gap between technology and business strategy, contributing to innovative "
        "solutions and meaningful international cooperation.",
    ],
    "highlights": [
        ("bi-mortarboard", "Baylor University", "B.B.A. Finance & MIS · 4.0 GPA · May 2028"),
        ("bi-award", "Best Presenter Award", "Ethics Case Competition, 2025"),
        ("bi-airplane", "Aviation industry", "Long-term career focus"),
        ("bi-translate", "Languages", "English (native), Hungarian (advanced)"),
        ("bi-passport", "Citizenship", "United States & Hungary (EU)"),
    ],
    # Work eligibility: no visa or sponsorship needed in any of these countries.
    "work_eligibility": {
        "headline": "Authorized to work in 32 countries, no visa sponsorship needed",
        "regions": [
            ("bi-flag", "United States", "U.S. citizen"),
            ("bi-stars", "All 27 European Union countries",
             "Hungarian citizen, so an EU citizen with the right to live and work anywhere in the EU"),
            ("bi-globe-europe-africa", "Norway, Iceland, Liechtenstein & Switzerland",
             "Covered by the same free-movement rules through the EEA and the EU–Swiss agreement"),
        ],
    },
}

# Everywhere I've lived, in order. Shown on the interactive globe on the About page.
# country_id = the country's ISO numeric code (used to highlight it on the map).
PLACES = [
    {"city": "Tulsa", "country": "United States", "country_id": "840",
     "lat": 36.154, "lon": -95.993, "years": "2005 – 2006",
     "title": "Where it started",
     "detail": "Born in Tulsa, Oklahoma, in 2005, and lived here for about a year."},
    {"city": "Tunis", "country": "Tunisia", "country_id": "788",
     "lat": 36.853, "lon": 10.270, "years": "2006 – 2012",
     "title": "First school",
     "detail": "Six years in Tunisia, where I started school at the American Cooperative School of Tunis (ACST)."},
    {"city": "Abu Dhabi", "country": "United Arab Emirates", "country_id": "784",
     "lat": 24.420, "lon": 54.580, "years": "2012 – 2022",
     "title": "Ten years in the Gulf",
     "detail": "Grades 1 through 10 at GEMS American Academy (GAA) in Abu Dhabi."},
    {"city": "Budapest", "country": "Hungary", "country_id": "348",
     "lat": 47.569, "lon": 18.900, "years": "2022 – 2024",
     "title": "IB and graduation",
     "detail": "Finished high school (grades 11 and 12) at the American International School of Budapest (AISB) "
               "in Nagykovácsi, in the IB program. Graduated in 2024."},
    {"city": "Waco", "country": "United States", "country_id": "840",
     "lat": 31.549, "lon": -97.113, "years": "2024 – present",
     "title": "Baylor University",
     "detail": "Studying Finance and Management Information Systems at Baylor. Graduating in May 2028."},
]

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
        "business_problem": "The client ran pickleball leagues on an app called Swish, which capped "
                            "leagues at about 12 games, couldn't share a fixed number of courts between "
                            "several divisions, had no time element (like a 4-week season) and had no "
                            "way to verify the scores players entered. That left the organizer building "
                            "schedules by hand. Rally replaces that manual work: the organizer enters "
                            "players and a few settings, and the app does the rest.",
        "description": "Organizers create a competition with levels and divisions, and players join "
                       "with a join code or QR code. When sign-ups close, Rally builds teams and a "
                       "full season schedule, packing matches onto the available courts so no "
                       "player is double booked. Players enter scores on game day, the opposing "
                       "team confirms or disputes them, and standings and playoff brackets update "
                       "automatically.",
        "tools_used": "Python, Django, SQLite, HTML/CSS, JavaScript, Claude Code, WhiteNoise, Render, Git/GitHub, VS Code",
        "key_features": "Automatic round-robin and scramble scheduling across a limited number of courts\n"
                        "Join and spectator codes with QR codes, so players sign up from their phones\n"
                        "Score entry with opponent confirmation and disputes\n"
                        "Live standings and elimination brackets with automatic seeding and byes\n"
                        "Player accounts with career stats and match history\n"
                        "Security: role-based access, brute-force limits, Content Security Policy\n"
                        "82 automated tests covering scheduling, scoring, brackets and security",
        "role": "I built the entire application myself, using Claude Code as an AI coding partner: "
                "gathering the client's requirements, designing the data model, the scheduling engine, "
                "score verification, brackets, security, 82 automated tests and the Render deployment. "
                "I also wrote a code walkthrough and a user guide (both downloadable on this page).",
        "challenges": "Scheduling every game (who, when and on which court) for up to 12 divisions "
                      "sharing 8 courts, where each division has its own match length and court limit, "
                      "and one person may play in two divisions but can never be on two courts at once.",
        "solution": "I built a three-step scheduling engine. (1) Matchups: a round-robin \"circle "
                    "method\" whose rotation continues week to week, so teams stay fixed while opponents "
                    "change; in scramble the same method runs on players, so everyone partners with "
                    "everyone once a night. (2) Availability: teams with an absent player sit out that "
                    "week. (3) Court packing: the engine steps through the night minute by minute, and "
                    "divisions take turns claiming free courts up to their cap. A game starts only when "
                    "its court and all four people are free for the whole match, so nobody is double "
                    "booked, and games that don't fit wait for the next slot, so everyone still plays. "
                    "A preview shows the result before anything is saved, and played weeks are never rebuilt.",
        "lessons_learned": "[TODO: e.g. how to split a large Django project into apps, write tests, "
                           "and secure a site before putting it on the public internet.]",
        "business_impact": "",
        "image": "",
        "github_url": "https://github.com/BotTheBots/pickleball-league",
        "demo_url": "",   # [TODO: https://your-app.onrender.com]
        "video_embed_url": "",
        "live_embed_url": "",
        "documents": [
            ["How the code works (PDF)", "docs/rally/Rally_How_the_Code_Works.pdf",
             "20-page walkthrough: architecture, data model, scheduling engine, security, tests"],
            ["User guide (PDF)", "docs/rally/Rally_User_Guide.pdf",
             "14-page guide for organizers, players and spectators"],
        ],
        "gallery": [],
    },
]

# Skills: name, category, slugs of the projects that used it, and (optional) where else I used it.
SKILLS = [
    ("Prompt engineering", "ai", ["chatbase-chatbot", "langchain-agent", "ai-movie-trailer"], ""),
    ("Chatbase", "ai", ["chatbase-chatbot"], ""),
    ("n8n workflow automation", "ai", ["n8n-handyman-scheduler"], ""),
    ("LangChain", "ai", ["langchain-agent"], ""),
    ("Generative media (Google AI Studio)", "ai", ["ai-movie-trailer"], ""),
    ("AI-assisted development (Claude Code)", "ai", ["rally-pickleball-league"], ""),
    ("Python", "programming", ["langchain-agent", "machine-learning-model", "rally-pickleball-league"], ""),
    ("scikit-learn", "programming", ["machine-learning-model"], ""),
    ("pandas", "programming", ["machine-learning-model"], ""),
    ("SQL", "programming", [], ""),
    ("Docker", "programming", ["n8n-handyman-scheduler"], ""),
    ("Git & GitHub", "programming", ["rally-pickleball-league"], ""),
    ("Django", "web", ["rally-pickleball-league"], "This portfolio site"),
    ("HTML, CSS & Bootstrap", "web", ["rally-pickleball-league"], "This portfolio site"),
    ("Deployment (Render)", "web", ["rally-pickleball-league"], "This portfolio site"),
    ("Microsoft Excel", "business", [], "Microsoft Office Specialist: Excel Associate certification"),
    ("Financial analysis & due diligence", "business", [],
     "I-CELL internship: due diligence for a cross-border acquisition"),
    ("Data analysis", "business", ["machine-learning-model"],
     "Baylor research: building structured datasets from research data"),
    ("Process optimization & SOP development", "business", ["n8n-handyman-scheduler"],
     "Baylor research: wrote the team's standard operating procedures"),
    ("Requirements documentation", "business", ["rally-pickleball-league"], ""),
    ("Stakeholder communication", "business", [],
     "Baylor research: coordinating 8 researchers, participants and faculty"),
]

# Resume entries: kind (education / work / leadership), title, organization, location, dates, bullets.
EXPERIENCE = [
    ("education", "Bachelor of Business Administration, Finance & Management Information Systems",
     "Baylor University", "Waco, TX", "Expected May 2028",
     "GPA: 4.0\n"
     "Dean's Academic Honors List: Fall 2024 – Spring 2026\n"
     "Ethics Case Competition – Best Presenter Award (2025)"),
    ("work", "Lead Undergraduate Research Assistant", "Baylor University", "Waco, TX",
     "Jan 2026 – Present",
     "Lead a team of 8 researchers coordinating the execution of about 15 studies weekly, ensuring efficient operations and on-time project completion\n"
     "Oversee data collection and quality control procedures across concurrent projects to maintain data accuracy and consistency\n"
     "Analyze research literature and qualitative data to develop structured datasets\n"
     "Developed and implemented standard operating procedures that improved workflow consistency and efficiency\n"
     "Coordinate communication among team members, participants and faculty stakeholders to keep projects on schedule\n"
     "Partner with faculty to assess project performance, track progress and support data-driven decisions"),
    ("work", "Summer Administrative Intern", "I-CELL", "Budapest, Hungary", "Summer 2023",
     "Analyzed financial, legal and operational due diligence materials for a cross-border acquisition\n"
     "Reviewed transaction documents to identify financial and operational risks\n"
     "Supported transaction analysis through advisor evaluation, documentation review and business research\n"
     "Prepared executive briefing materials summarizing negotiations and key business considerations\n"
     "Assessed operational performance drivers to support strategic decision-making"),
    ("leadership", "B&I LLC Leadership Council", "Baylor University", "", "", ""),
    ("leadership", "Student for Environmental Equity", "Baylor University", "", "", ""),
    ("leadership", "BGS Honor Society", "Baylor University", "", "", ""),
]
