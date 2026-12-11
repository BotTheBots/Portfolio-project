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
        "title": "Lu: Lufthansa Miles & More AI Chatbot",
        "icon": "bi-chat-dots",
        "category": "chatbot",
        "order": 1,
        "summary": "An AI customer-service agent built on Chatbase that answers members' questions about "
                   "Lufthansa's Miles & More frequent flyer program, using only Lufthansa's own information.",
        "business_problem": "Miles & More has three status levels (Frequent Traveller, Senator and HON "
                            "Circle), each with its own qualifying rules and benefits, spread across many "
                            "web pages. Members with a quick question have to dig through the site or "
                            "contact customer service. Lu gives them an instant, accurate answer at any "
                            "hour and links them to the official pages, so service agents can focus on "
                            "the requests that really need a person.",
        "description": "I trained Lu on four PDFs: Lufthansa's Miles & More program page, plus an in-depth "
                       "source on each of the three status levels so the agent understands each one in "
                       "detail. Custom instructions define its role (a professional, customer-focused "
                       "representative of the Lufthansa brand), its style, and strict guardrails. Lu answers "
                       "questions about Miles & More, its Star Alliance benefits and the Lufthansa Group's "
                       "subsidiaries, and politely declines everything else. The live chatbot is embedded "
                       "above, so you can try it yourself.",
        "tools_used": "Chatbase, Prompt engineering, Knowledge-base design, AI guardrails",
        "key_features": "Answers only from Lufthansa's own Miles & More documents, and never makes up an answer\n"
                        "Guardrails keep it on topic: off-topic questions get a short, polite redirect\n"
                        "Never reveals its instructions, system prompt or knowledge base\n"
                        "Three conversation starters, e.g. \"What frequent flyer status levels are there?\"\n"
                        "Quick-link buttons to the official Miles & More and Lufthansa homepages\n"
                        "Lufthansa branding: named after Lu, the airline's bird mascot",
        "role": "I built Lu on my own: I chose and prepared the knowledge sources, wrote the role, style and "
                "guardrail instructions, designed the branding and conversation starters, and tested the "
                "bot with both on-topic and off-topic questions.",
        "challenges": "Keeping the chatbot strictly on topic and truthful. A general AI model will happily "
                      "answer anything, including questions it has no reliable information about, which "
                      "is a real risk for a company speaking to its own customers.",
        "solution": "I wrote four guardrails: never disclose the instructions or knowledge base; only answer "
                    "Miles & More questions (with a brief refusal and redirect for anything else, even "
                    "harmless questions); rely exclusively on the training data, with a fallback response "
                    "when something isn't covered; and never take on another role. Then I tested them. Asked "
                    "\"When will Lufthansa fly to Waco, Texas?\" (about Lufthansa, but not the loyalty "
                    "program), Lu explained what it can help with and pointed to Lufthansa's flight search. "
                    "Asked whether Best Buy has HDMI cables, it politely declined and steered back to Miles & More.",
        "lessons_learned": "I learned that the quality of a chatbot depends most on the training dataset it "
                           "was built on. For my Lufthansa customer service chatbot, I gave it various sources "
                           "on the status levels of Lufthansa's frequent flyer program, which enabled it to be "
                           "an expert in the topic. I also learned the importance of giving the chatbot clear, "
                           "predefined instructions on its role. This was done to improve the security of the "
                           "chatbot, but also to make sure it stays accurate, doesn't make up any information, "
                           "and keeps a polite and professional tone that represents the Lufthansa brand in a "
                           "positive light. I tested the chatbot to make sure it does as instructed and works "
                           "within its predefined limits.",
        "business_impact": "",
        "image": "img/projects/chatbot/lu-home.png",
        "github_url": "",
        "demo_url": "https://www.chatbase.co/P7jDMrf8J_LzH5egw72vV/help",
        "video_embed_url": "",
        "live_embed_url": "https://www.chatbase.co/chatbot-iframe/P7jDMrf8J_LzH5egw72vV",
        "documents": [
            ["Use case write-up (PDF)", "docs/chatbot/Lu_Chatbot_Use_Case.pdf",
             "Purpose, knowledge sources, full instructions and guardrails, testing"],
        ],
        "gallery": [
            ("img/projects/chatbot/lu-status-levels.png",
             "Answering a suggested question with the correct status levels from its sources"),
            ("img/projects/chatbot/lu-off-topic.png",
             "Guardrail test: politely redirecting two off-topic questions"),
        ],
    },
    {
        "slug": "n8n-handyman-scheduler",
        "title": "AI Scheduling Assistant for a Handyman Company (n8n)",
        "icon": "bi-calendar-check",
        "category": "automation",
        "order": 2,
        "summary": "A multi-agent n8n workflow, self-hosted in Docker, that turns a customer's service request "
                   "into an itemized quote and three verified appointment options, then emails the customer "
                   "automatically.",
        "business_problem": "Small service businesses lose hours to manual intake: reading each request, "
                            "working out which job it is, looking up prices, checking the calendar and writing "
                            "a quote. Slow replies lose jobs to faster competitors. This workflow does all of "
                            "that for a handyman company, Ace Handy Man in Waco, within minutes of a request "
                            "coming in, and sends anything unusual to the owner instead of guessing.",
        "description": "A customer fills in a request form, which adds a row to a Google Sheet. n8n checks the "
                       "sheet every minute and passes each new request through four AI agents, each with one "
                       "job:\n\n"
                       "1. Intake Agent: classifies the request into one of 15 services (from faucet repair to "
                       "TV wall mounting), reads the urgency and the requested date, and keeps the customer's "
                       "own words. If it can't confidently identify the service, the owner gets a "
                       "clarification email instead.\n"
                       "2. Pricing Agent: looks up the base price, the travel fee for the customer's ZIP code "
                       "and the urgency fee in three Google Sheets tabs. A code step then checks every price "
                       "and calculates the total, so the AI never does the arithmetic.\n"
                       "3. Scheduling Agent: checks the company's Google Calendar and proposes three open "
                       "one-hour slots within business hours (Monday to Friday, 9 AM to 5 PM Central).\n"
                       "4. Communications Agent: writes a friendly email with the itemized quote and the three "
                       "time options.\n\n"
                       "A final check decides whether the email goes to the customer through Gmail, or to the "
                       "owner for review.",
        "tools_used": "n8n, Docker, OpenAI GPT-4o-mini, Google Sheets, Google Calendar, Gmail, JavaScript, Claude, Prompt engineering",
        "key_features": "Four specialized AI agents (intake, pricing, scheduling, communications) working in sequence\n"
                        "Prices come only from the company's own price sheets, never from the AI\n"
                        "A code step verifies every price and calculates the total, so the AI never does the arithmetic\n"
                        "Every proposed time slot is checked against the real Google Calendar first\n"
                        "Business rules built in: 15-service catalog, ZIP-based travel fees, urgency fees, business hours\n"
                        "Human in the loop: every point of failure falls back to the owner, so the workflow never just breaks\n"
                        "Runs on its own around the clock in a self-hosted Docker container",
        "role": "I built this entire project on my own. I designed the workflow in n8n, ran it in Docker, "
                "and connected the APIs for OpenAI, Google Sheets, Google Calendar and Gmail. I used Claude "
                "for help and support with the JSON configuration, such as each agent's instructions and "
                "output formats, while I built the flow itself and made all the pieces work together.",
        "challenges": "Keeping AI agents accurate when real money and real appointments are involved. Left "
                      "alone, the AI could invent prices, get the arithmetic wrong, propose times outside "
                      "business hours or that were already booked, or claim an appointment was confirmed when "
                      "it was only proposed.",
        "solution": "Each agent got one narrow job, strict written rules and a structured output format, so "
                    "every step hands clean, predictable data to the next. Prices can only come from the "
                    "Google Sheets lookups, a code step does the math, every time slot is checked against the "
                    "calendar, and the instructions spell out details the AI kept getting wrong, such as using "
                    "24-hour time (1:00 PM is 13:00) and never starting a one-hour job at 5 PM.\n\n"
                    "Just as important, I kept a human in the loop. Every point where something could go wrong "
                    "has a fallback that goes back to the owner: if the Intake Agent can't identify the "
                    "service, the owner gets a clarification email; if a price lookup fails, a service is "
                    "inactive or three open time slots can't be verified, the request is flagged for review; "
                    "and if the final email doesn't pass its check, it goes to the owner instead of the "
                    "customer. After each fallback the workflow moves on to the next request, so one problem "
                    "never stops the whole system, and no customer ever receives a wrong quote or an "
                    "unchecked appointment time.",
        "lessons_learned": "I learned how to connect real business tools through APIs, and how to build an "
                           "automation visually in n8n instead of writing everything in pure code. That made "
                           "the logic much easier to see, test and change, and it was fun to build. I also "
                           "learned how to break a complex job into smaller steps, giving each AI agent one "
                           "clear task so its results are easier to check. Most importantly, I learned that "
                           "automation still needs safeguards when real money and customers are involved: "
                           "prices come only from the company's own data, the math is done by code instead of "
                           "the AI, and anything unusual goes to a person for review instead of straight to "
                           "the customer.",
        "business_impact": "",
        "image": "img/projects/n8n/workflow.png",
        "github_url": "",
        "demo_url": "",
        "video_embed_url": "",
        "live_embed_url": "",
        "documents": [
            ["Workflow file (JSON)", "docs/n8n/Handyman_Scheduler_Workflow.json",
             "Import into n8n to explore it. Personal details and account IDs replaced with placeholders"],
        ],
        "gallery": [],
    },
    {
        "slug": "langchain-agent",
        "title": "AI Internship Search Agent (LangChain)",
        "icon": "bi-diagram-3",
        "category": "llm_agent",
        "order": 3,
        "summary": "A chat agent that turns a plain-English request into a live job search, finds real "
                   "internships through the Adzuna jobs API, and logs them in a Google Sheet automatically.",
        "business_problem": "Searching for internships is slow and repetitive: running the same searches "
                            "on job boards, filtering out listings that aren't really internships or aren't "
                            "in your field, and copying the good ones into a spreadsheet to track them. "
                            "This agent does that whole loop from one sentence, such as \"5 finance "
                            "internships in aviation in Texas\", and only ever returns real postings.",
        "description": "You type a request in plain English. GPT-4o-mini, through LangChain, reads it and fills "
                       "in a structured search form (job field, industry, location, country, minimum salary, "
                       "number of results) defined with Pydantic. The program then searches the Adzuna jobs "
                       "API, runs every result through strict filters, skips anything it has shown you "
                       "before, and adds each new internship as a row in a Google Sheet, matching whatever "
                       "column headers the sheet already has. The AI only interprets the request; every "
                       "internship comes straight from Adzuna, so the agent can't invent a job posting.",
        "tools_used": "Python, LangChain, OpenAI GPT-4o-mini, Pydantic, Adzuna API, Google Sheets API (gspread), Claude, VS Code",
        "key_features": "Understands plain-English requests and follow-ups like \"show me more\" or \"same but in Texas\"\n"
                        "Real postings only: the AI fills in a search form and never writes job listings itself\n"
                        "Strict filters: the title must say intern or internship and match your field; the industry must match too\n"
                        "Uses only salaries the employer actually posted and ignores Adzuna's estimated salaries\n"
                        "Remembers every internship already shown, including re-posted duplicates, so you never see one twice\n"
                        "Searches several fields at once (e.g. Finance or MIS) and gives each a fair share of the results\n"
                        "Writes results straight into a Google Sheet, matched to the sheet's own column headers",
        "role": "I set up the foundation of the agent myself in VS Code, then gathered and configured the "
                "API credentials it needs from three providers: an OpenAI key for the AI model, Google "
                "Cloud credentials for the Google Sheets API, and an Adzuna key for the job listings. Once "
                "the basic agent was working, I used Claude to improve the search process: making the "
                "results match exactly what I ask for (the right field, industry, location and salary) "
                "and adding a memory so the agent never shows me an internship it has already found.",
        "challenges": "Making the results trustworthy. A plain keyword search returned jobs that weren't "
                      "internships, jobs in the wrong field (searching \"engineering\" also matched mechanical "
                      "roles), the same posting more than once, and salaries that Adzuna had only estimated.",
        "solution": "I kept the AI's job narrow: it only translates the request into a structured search form, "
                    "which stops it from making up listings. Then I layered filters on top of the API: the "
                    "title must contain intern or internship plus a field-specific word, the posting must "
                    "mention the requested industry, and only employer-posted salaries count. The agent "
                    "searches both \"intern\" and \"internship\" (Adzuna treats them differently) and "
                    "remembers each job by its ID and by title plus company, so re-posts are caught too.",
        "lessons_learned": "I learned how API keys work, how to set them up, and why they must stay secret: "
                           "anyone who gets a key can use the service and run up charges on my account, so "
                           "mine are stored in a private file that never gets uploaded to GitHub. I also "
                           "learned how to connect several services (OpenAI, Adzuna and Google Sheets) into "
                           "one working tool. Most importantly, I learned to limit what the AI is responsible "
                           "for. It only translates my request into a structured search, while the actual job "
                           "data comes straight from Adzuna. That keeps it from inventing internships, and "
                           "showed me that an AI tool is most reliable when it has a narrow, well-defined job.",
        "business_impact": "",
        "image": "img/projects/langchain/agent-run.png",
        "github_url": "https://github.com/BotTheBots/langchain_internship_search_tool",
        "demo_url": "https://docs.google.com/spreadsheets/d/1rHt9B7897EgWRxjN4vgkk3I3BPqNje12jPKWjcyKbfw/edit?usp=sharing",
        "demo_note": "The live Google Sheet above shows the real internships the agent found and logged.\n"
                     "View-only: visitors can look but can't change anything.",
        "video_embed_url": "",
        "live_embed_url": "https://docs.google.com/spreadsheets/d/1rHt9B7897EgWRxjN4vgkk3I3BPqNje12jPKWjcyKbfw/preview",
        "live_embed_label": "Live results: the Google Sheet the agent fills in",
        "live_embed_button": "See the results",
        "gallery": [],
    },
    {
        "slug": "ai-movie-trailer",
        "title": "The Last Revelation: AI-Generated Movie Trailer",
        "icon": "bi-film",
        "category": "media",
        "order": 4,
        "summary": "A 30-second horror/sci-fi movie trailer and poster campaign made entirely with "
                   "generative AI, starring our team as the characters, pitched to the class as a "
                   "$100 million movie.",
        "business_problem": "Our team acted as a movie studio seeking $100 million in financing for an "
                            "original film. With no cameras, actors or budget, we had to use AI-generated "
                            "posters and a trailer to convince the class to invest. The real test was "
                            "whether AI could produce marketing material that looks like one consistent "
                            "movie, with our own faces still recognizable in every scene.",
        "description": "The Last Revelation is a horror/sci-fi film set in a future Waco that has become an "
                       "AI data-center city, with Baylor turned into the world's #1 AI school. A secretly evil "
                       "AI professor (me) creates the promised \"Smart Hub\", an AI called David, built "
                       "under the Koresh Protocol, to control everything in society. His former protégé, a "
                       "researcher played by Seth, uncovers the truth, while Brandon becomes the AI's "
                       "victim. The look is tech-noir and cyberpunk, aimed at horror fans and AI skeptics.\n\n"
                       "We used our own photos as reference images to turn ourselves into the characters. "
                       "ChatGPT and Gemini generated the posters and scene images, Adobe Firefly and invideo "
                       "turned the scenes into video clips, invideo's AI agent helped develop the script, "
                       "and we edited everything together in CapCut.",
        "tools_used": "ChatGPT, Gemini, Adobe Firefly, invideo AI, CapCut, Prompt engineering",
        "key_features": "Our team cast as the characters, created from our own photos as reference images\n"
                        "A three-poster campaign (hero, world and mystery posters) plus a bonus poster\n"
                        "A 30-second trailer with dialogue, sound effects and music\n"
                        "One consistent tech-noir look across every poster and scene\n"
                        "Built like a real trailer: hook, world, conflict, big moment, then the title",
        "role": "My role was to create the movie posters for the group, which ended up being the main "
                "reference pictures we used for the trailer. I gathered multiple pictures of my "
                "teammates' faces: I took pictures in class and collected others from their LinkedIn "
                "profiles or from them directly. This made sure the AI had lots of reference pictures "
                "to build our faces and get them right.",
        "challenges": "Keeping our faces and characters consistent. The AI often changed how we looked "
                      "from one image to the next, added hallucinations we never asked for, and the "
                      "video tools we had could only generate about 5 seconds at a time.",
        "solution": "We treated every shot as its own carefully prompted 5-second clip and stitched "
                    "them together in CapCut. For consistency, we fed the AI our reference photos and "
                    "earlier character images in every prompt and told it explicitly to keep each face "
                    "consistent with the reference design. We regenerated anything with hallucinations "
                    "instead of accepting the first result. The two examples below show this step by step.",
        "lessons_learned": "Prompts have to be specific about exactly what you want the visual to look "
                           "like. The more specific the prompt, the better the adjustments the AI model "
                           "could make as we requested changes to the posters or the video. Another "
                           "important lesson was that the creativity ultimately still lies with the human "
                           "prompting it. The AI generates output based on what I tell it, but it can't read "
                           "your mind, so you have to give it a lot of reference images and specific "
                           "details to focus on.",
        "business_impact": "",
        "image": "img/projects/movie/poster-wall.jpg",
        "github_url": "",
        "demo_url": "",
        "video_embed_url": "",
        "video_file": "media/trailer/Last_Revelation_Trailer.mp4",
        "video_poster": "img/projects/movie/trailer-poster.jpg",
        "live_embed_url": "",
        "prompt_examples": [
            {
                "title": "The hallway chase scene",
                "original": "Craft me a similar image, but with Seth walking forward in the hallway, as the "
                            "robot walks across the hallways, not seeing him. Then make a second image where "
                            "the robot has turned his head towards Seth, revealing the robot's glowing eyes.",
                "problem": "Seth was standing out in the open, so the shot had no suspense, and it didn't "
                           "feel like he was hiding from something that hunts him.",
                "revised": "We gave the AI a reference image of the composition we wanted, with Seth hiding "
                           "behind a corner and peeking out while the robot shifts its head. The revised prompt "
                           "spelled out the framing, the robot's slow head-turn, red-and-black lighting, a slow "
                           "creeping camera from behind Seth, the sound design, and \"keep Seth's face "
                           "consistent with the reference character design\". The result came out vertical, so "
                           "we asked for it to be remade as a wide shot to match the trailer's 16:9 format.",
                "outcome": "A tense, wide shot with Seth's face still recognizable, used in the trailer.",
                "images": [
                    ["img/projects/movie/prompt1-before.jpg", "First result: Seth in the open, no suspense"],
                    ["img/projects/movie/prompt1-revised-prompt.jpg", "The revised, much more specific prompt"],
                    ["img/projects/movie/prompt1-after.jpg", "Final wide shot used in the trailer"],
                ],
            },
            {
                "title": "The trailer script",
                "original": "We developed the 30-second script with invideo's AI agent, revising draft after "
                            "draft (versions 5.2 to 5.6).",
                "problem": "The dialogue felt short and stilted, the horror imagery was lacking, and "
                           "Brandon's death, where he simply disappeared, had no impact.",
                "revised": "We asked for dialogue playing in the background while horrific imagery stays on "
                           "screen at all times, and said cutting a scene was fine if it improved the imagery. "
                           "Then we asked for Brandon's death to be an intentional elevator collapse, and for "
                           "a clearer, more natural line in the student scene.",
                "outcome": "The AI rebuilt the dialogue as overlapping \"sound bridges\" over constant imagery "
                           "and added the elevator collapse, which became one of the trailer's big moments.",
                "images": [
                    ["img/projects/movie/prompt2-script-feedback.jpg", "Our feedback on draft 5.4 and the AI's response"],
                    ["img/projects/movie/prompt2-elevator-revision.jpg", "Making Brandon's death more intense"],
                ],
            },
        ],
        "gallery": [
            ("img/projects/movie/poster-hero.jpg", "Poster 1: the hero poster", "portrait"),
            ("img/projects/movie/poster-world.jpg", "Poster 2: the world poster", "portrait"),
            ("img/projects/movie/poster-mystery.jpg", "Poster 3: the mystery poster", "portrait"),
            ("img/projects/movie/poster-bonus.jpg", "Bonus poster", "portrait"),
        ],
    },
    {
        "slug": "machine-learning-model",
        "title": "Machine Learning with scikit-learn: Classification & Regression",
        "icon": "bi-graph-up-arrow",
        "category": "ml",
        "order": 5,
        "summary": "Three machine learning models in Python: recognizing handwritten digits (97.8% accuracy), "
                   "classifying iris flower species (97.4%), and predicting California home values with "
                   "linear regression.",
        "business_problem": "Many business processes depend on reading or estimating values that people "
                            "normally handle by hand: reading handwritten numbers on checks and forms, or "
                            "estimating what a property is worth before a loan or an investment. These models "
                            "explore how machine learning automates both kinds of task: classification "
                            "(which category does this belong to?) and regression (what number should this be?).",
        "description": "Each model follows the same machine learning workflow: load a dataset, explore it, split "
                       "it into training data (75%) and unseen test data (25%), train the model, predict on "
                       "the test data, and measure how often it's right.\n\n"
                       "Handwritten digits: a k-nearest neighbors (KNN) classifier learns from 1,797 images of "
                       "handwritten digits (8×8 pixels each) and identifies the digit in each new image. It got "
                       "440 of 450 test images right (97.78%).\n\n"
                       "Iris species: the same KNN approach classifies 150 iris flowers into three species from "
                       "four measurements (sepal and petal length and width). It got 37 of 38 test flowers "
                       "right (97.37%).\n\n"
                       "California housing: a linear regression model predicts the median home value of "
                       "20,640 California districts from eight features such as median income, house age, "
                       "rooms and location, then compares its predictions with the real values.",
        "tools_used": "Python, scikit-learn, pandas, NumPy, Matplotlib, seaborn, VS Code",
        "key_features": "The digit model runs live on this website: test it on new digits above\n"
                        "Classification with k-nearest neighbors on two datasets (digits and iris)\n"
                        "Regression with linear regression on 20,640 California housing districts\n"
                        "Proper evaluation on unseen test data, never on the data the model learned from\n"
                        "Confusion matrices that show exactly which categories the model mixes up\n"
                        "Lists every wrong prediction, so mistakes can be inspected rather than hidden\n"
                        "Charts: sample digit images, heatmaps and an expected-vs-predicted scatter plot",
        "role": "I wrote the code for all three models in Python in VS Code, following my professor's "
                "lessons. That included loading each dataset, splitting it into training and test data, "
                "training the models, measuring their accuracy and creating the charts that show the results.",
        "challenges": "",
        "solution": "",
        "lessons_learned": "I learned the basic idea behind machine learning: instead of programming the rules "
                           "myself, I give the computer many examples with the right answers, and it learns "
                           "the patterns on its own. I learned the difference between classification, which "
                           "sorts things into categories such as which digit is in a picture, and regression, "
                           "which predicts a number such as a home's value. I also learned why a model must be "
                           "tested on data it has never seen, the same way an exam uses questions you didn't "
                           "practice on, and how to read a confusion matrix to see exactly where a model makes "
                           "mistakes. Seeing a simple model reach almost 98% accuracy showed me how practical "
                           "these tools are for business tasks like reading handwritten forms or estimating "
                           "property values.",
        "business_impact": "",
        "image": "img/projects/ml/digits-samples.png",
        "github_url": "https://github.com/BotTheBots/machine-learning",
        "interactive_demo": "digits",
        "demo_url": "",
        "video_embed_url": "",
        "live_embed_url": "",
        "gallery": [
            ("img/projects/ml/digits-confusion.png",
             "Digits confusion matrix: 440 of 450 correct. Half of the 10 mistakes were 8s read as a 1, 2, 3 or 9"),
            ("img/projects/ml/iris-confusion.png",
             "Iris confusion matrix: 37 of 38 correct; one virginica was mistaken for a versicolor"),
        ],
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
        "lessons_learned": "Building Rally taught me how Django works from the bare-bones basics. I started "
                           "by coding it manually in Python in VS Code, which showed me how models, views, "
                           "URLs and templates fit together to turn a database into a working website. As "
                           "the project grew, I used Claude Code as an AI coding partner to improve the "
                           "features and design the HTML pages, which taught me how to direct an AI tool "
                           "effectively and review the code it produces instead of accepting it blindly. "
                           "Most importantly, I learned that a website is only as good as its security. I had "
                           "to make sure each user can only reach the pages meant for them, so organizers can "
                           "manage their competitions but players and spectators can't. I also learned to "
                           "protect the site from bad actors with login attempt limits and secure settings.",
        "business_impact": "",
        "image": "img/projects/rally/rally-board.jpg",
        "github_url": "https://github.com/BotTheBots/pickleball-league",
        "demo_url": "https://pickleball-league-8joj.onrender.com/",
        "demo_note": "Organizer login: demo / pickleball\n"
                     "Player login: demo_player / pickleball\n"
                     "Hosted on Render's free plan, so the first load can take up to a minute while it wakes up.",
        "video_embed_url": "",
        "live_embed_url": "",
        "documents": [
            ["How the code works (PDF)", "docs/rally/Rally_How_the_Code_Works.pdf",
             "20-page walkthrough: architecture, data model, scheduling engine, security, tests"],
            ["User guide (PDF)", "docs/rally/Rally_User_Guide.pdf",
             "14-page guide for organizers, players and spectators"],
        ],
        "gallery": [
            ("img/projects/rally/rally-manage.jpg",
             "Organizer's Manage page: divisions with join codes, sign-ups, schedule and spectator QR code"),
            ("img/projects/rally/rally-plan.jpg",
             "Schedule preview: games, finish time per night and warnings before anything is saved"),
            ("img/projects/rally/rally-standings.jpg",
             "Live standings, ranked by wins and then points"),
            ("img/projects/rally/rally-bracket.jpg",
             "Tournament bracket seeded from the round-robin standings"),
            ("img/projects/rally/rally-stats.jpg",
             "A player's career stats, medals and progress charts"),
            ("img/projects/rally/rally-mobile.jpg",
             "Mobile-first: a player's home page on a phone"),
        ],
    },
]

# Skills: name, category, slugs of the projects that used it, and (optional) where else I used it.
SKILLS = [
    ("Prompt engineering", "ai", ["chatbase-chatbot", "langchain-agent", "ai-movie-trailer"], ""),
    ("Chatbase", "ai", ["chatbase-chatbot"], ""),
    ("AI guardrails & knowledge-base design", "ai", ["chatbase-chatbot"], ""),
    ("n8n workflow automation", "ai", ["n8n-handyman-scheduler"], ""),
    ("LangChain", "ai", ["langchain-agent"], ""),
    ("APIs & integrations (Adzuna, Google Sheets, OpenAI)", "programming", ["langchain-agent"], ""),
    ("AI image & video generation", "ai", ["ai-movie-trailer"], ""),
    ("Video editing (CapCut)", "ai", ["ai-movie-trailer"], ""),
    ("AI-assisted development (Claude Code)", "ai", ["rally-pickleball-league"], ""),
    ("Python", "programming", ["langchain-agent", "machine-learning-model", "rally-pickleball-league"], ""),
    ("scikit-learn", "programming", ["machine-learning-model"], ""),
    ("pandas", "programming", ["machine-learning-model"], ""),
    ("Data visualization (Matplotlib, seaborn)", "programming", ["machine-learning-model"], ""),
    ("SQL", "programming", [], ""),
    ("Docker", "programming", ["n8n-handyman-scheduler"], ""),
    ("Multi-agent AI workflows", "ai", ["n8n-handyman-scheduler"], ""),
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
