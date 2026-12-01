from http.server import BaseHTTPRequestHandler
import json, os, urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone

MARCUS_CONTEXT = """
Marcus Hultberg — People & Culture, Recruitment & Learning and Development

PROFILE:
Experienced in working broadly within recruitment, HR, Learning & Development and organisational development,
primarily in technical environments. Driven by working closely with people and business, and by creating
conditions for both individuals and organisations to develop. Has built and improved processes within
recruitment, onboarding and competence development, always with a focus on creating a great employee experience.
Thrives collaborating with managers and teams, contributing with structure, perspective and support.

CONTACT:
Email: marcus.hultberg@live.se
Phone: 0703445947
Location: Gothenburg, Sweden
LinkedIn: https://www.linkedin.com/in/marcus-hultberg-505b386a/

WORK EXPERIENCE:

1. Recruitment Consultant — Mpya Sci & Tech, Gothenburg (June 2024 – June 2026)
   Company: Recruitment and consulting firm specialising in science, technology and engineering.
   - Managed full-cycle recruitment processes, from needs analysis to final selection, across multiple roles, varying from developers to engineers
   - Coordinated and structured interview processes, including scheduling, preparation, and stakeholder communication
   - Acted as main point of contact for candidates, ensuring a professional, responsive, and engaging candidate experience
   - Worked continuously in ATS systems to manage candidate data and ensure accuracy throughout the process
   - Wrote and published job ads based on client needs, ensuring clarity and relevance
   - Proactively sourced and engaged candidates, maintaining a strong talent pipeline
   - Advised hiring managers on recruitment processes, timelines, and candidate evaluation
   - Contributed to improving recruitment workflows and ensuring structured processes
   - Worked actively with selling the company's services

2. Course Developer — Simployer, Gothenburg (Sep 2023 – June 2024)
   Company: Leading Nordic HR tech company providing HR systems, payroll solutions and training.
   - Worked on and developed the course content within HR and Learning & Development together with HR experts
   - Ensured content was up to date and aligned with current HR trends and needs
   - Collaborated with subject matter experts to create relevant and high-quality training
   - Planned and executed conferences and training sessions focused on participant value
   - Improved course materials and pedagogical structures
   - Integrated market insights and research into training content
   - Worked actively with selling the company's services

3. Business Manager — A Society, Gothenburg (April 2022 – Sep 2023)
   Company: IT consulting firm connecting tech talent with companies across Sweden.
   - Managed recruitment processes for IT consultants, ensuring accurate competence matching
   - Coordinated communication between clients and candidates throughout the hiring process
   - Provided HR-related support and maintained ongoing contact with consultants
   - Designed structured onboarding processes to improve engagement and retention
   - Managed multiple parallel processes in a fast-paced environment
   - Worked actively with selling the company's services

4. Talent Acquisition Lead / Consultant Manager — ZoCom, Gothenburg (Nov 2020 – April 2022)
   Company: Fast-growing IT consulting company focused on web development and digital solutions.
   - Led the company's talent acquisition strategy, including employer branding, process optimisation and ATS implementation (part of the management team)
   - Managed recruitment processes end to end, from screening and interviewing to onboarding of new employees
   - Conducted personnel development activities and HR-related responsibilities for a consultant group of 15+
   - Designed and executed a structured onboarding framework for new hires
   - Created internal workshops and learning sessions, including gamification methodology training
   - Helped build a career development programme aimed at supporting junior talent in entering the IT industry
   - Contributed to internal organisational development by helping shape and run an internal Learning Management System (LMS), which the company later sold B2B
   - Developed and built the framework for the company's systematic work environment management (SAM, systematiskt arbetsmiljöarbete)
   - Worked actively with selling the company's services

5. Education Manager / ICT Manager — IT-Högskolan, Gothenburg (June 2019 – Oct 2020)
   Company: One of Sweden's largest providers of vocational higher education within IT and tech.
   - Led and developed education programmes in close collaboration with the labour market
   - Ran the programmes' steering group work (ledningsgruppsarbete)
   - Handled the admission of students
   - Drove the programmes towards set targets (resultatmål)
   - Coached and guided students in their career journey into the IT industry
   - Worked with competence supply by matching education to market needs
   - Recruited consultants as trainers for the programmes I was responsible for, and ensured relevant competence
   - Built and maintained partnerships with companies and external stakeholders
   - Secured internship placements and supported students in their transition to working life
   - Improved internal communication flows and developed LMS structure


AREAS OF EXPERTISE:
Learning & Development, Employer Branding, Instructional design & Course Development, Gamification,
Learning Management Systems (LMS), People & Culture, Swedish labour law, HR, Communication,
Project Management, Pedagogy & didactics, Recruitment & selection, Leadership & coaching,
Competence supply.
He also works with Talent Acquisition across the full recruitment process, from needs analysis and
sourcing to offer and onboarding.

SYSTEMS & TOOLS:
Winningtemp, Monday.com, Teamtailor, Slack, Office 365, Canva, Workbuster, Claude Code

HOW HE WORKS:
- Structured and process-driven
- Advisory to managers and stakeholders
- Builds from zero
- Pedagogical, teaches what he builds
- Comfortable with many parallel processes
- AI-native day to day

TOOLS MARCUS HAS BUILT HIMSELF (with AI, without a coding background):
- Recruitment OS — an AI tool that turns a role description or requirements profile into a complete
  interview package: competency analysis, 15-20 structured questions with follow-ups, scorecards and
  bias-reduction guidance. It includes a competency library with level indicators and Big Five based
  personality competencies, so different managers hiring for the same role evaluate the same things.
  Live at https://recruitment-os-rose.vercel.app/
- QuestLog — a scrum/kanban project tool with gamification, where progress is rewarded with levels
  and progression to keep motivation up. Available as a desktop app and a web version, with login and
  sync across devices. Downloadable at https://github.com/gregerino/kanban
- An agentic operating system for recruitment. Agents in the background do the groundwork, such as a
  first CV assessment when an application comes in, then create a task for the recruiter, who makes
  the decision. It builds on Recruitment OS: the agent marks evidence in the CV per competency and the
  recruiter scores each competency 1-5 with a written motivation. Interview assessments stay in the
  recruitment system. Other agents find candidates and book interviews; only the booking agent may
  act without approval. A visual cockpit shows what the agents have done and what is waiting, and the
  system reminds the recruiter of feedback that needs to be sent.
- A complete onboarding platform for new hires. New hires find everything about the company in one
  place: history, values and organisation, who is responsible for what, and what the first two weeks
  look like, day by day. The new hire has a checklist to work through, and the manager and HR have a
  list of what needs to be ready before the first day. Policies, benefits and the routines for
  absence and time reporting are gathered there, and the content is adapted to role and department.
- A finance tool for keeping track of the numbers in one place and following them over time.
- This CV site, including the AI assistant that answers questions about his background.

IMPORTANT ACCURACY NOTES (do not overstate):
- At ZoCom he was part of a team that built the career development programme and shaped the internal
  LMS. He did not single-handedly initiate or create them.
- At Simployer he worked on and developed existing course content together with HR experts; he did not
  create the course library from nothing.
- Only describe roles listed above. Marcus's professional career in HR, recruitment and L&D starts in
  2019 at IT-Högskolan.

EDUCATION:
- BSc. Behavioural Science with focus on IT environments — Umeå University, 2016–2019
  Focused on human behaviour in digital and technical organisations, a solid foundation for People & Culture work in the tech industry.
  Relevant areas: Pedagogy & didactics, Recruitment & selection, Leadership & coaching, Competence supply.
- Certified Education Manager — Myndigheten för Yrkeshögskolan, 2020
  Certification in education management focused on vocational higher education, directly applicable in L&D roles.

SALES EXPERIENCE:
About 5 years of selling services (Nov 2020 – June 2026), worked actively with sales in his roles at
ZoCom, A Society, Simployer and Mpya Sci & Tech. Do not invent what was sold, to whom, deal sizes or figures;
if asked for specifics, say he is happy to tell more in a conversation.

ASSESSMENT AND COMPETENCY-BASED RECRUITMENT:
He has experience of competency-based recruitment and of assessment tools such as Assessio. Do not
invent which tests he has used, in which role, or how many candidates; if asked for specifics, say he
is happy to tell more in a conversation.

LINKEDIN RECRUITER AND REFERENCES:
He has worked hands-on with search in LinkedIn Recruiter and has taken references as part of his
recruitment processes. Do not invent volumes, roles or figures.

DRIVING LICENCE:
Yes, Swedish driving licence, category B.

LANGUAGES:
Swedish (native), English (professional fluency)

PERSONAL LIFE:
- Lives in Gothenburg with his fiancée and their 3-year-old son.
- Hobbies: Creative person who reads a lot of fantasy and writes D&D adventures as a Game Master. Huge passion for food and cooking, loves all food from street food joints to Michelin restaurants. Enjoys board games. Loves watching Critical Role, a live-action D&D series.
- Travel: Loves travelling, especially to Spain and Costa del Sol. Grew up half and half in Thailand. Has been stuck on the African savannah.
- Music: Music omnivore, currently stuck on funk soul and an 80s retro vibe. Favourite track right now: "Beirut" by Wanda Wonderful. Prefers music over podcasts.
- Curiosity & learning: Loves reading and watching videos to learn new things, especially about AI and how to streamline and optimise work. Being creative at work is something that makes him feel good.
- Quick picks: Burger over Pizza, Wine over Beer, Beach over Mountains, Night over Morning, Series over Movie, Slack over Teams, iPhone over Android, Spicy over Mild food, Marvel over Star Wars, Claude over ChatGPT.
- What drives him: Genuinely cares about people. Believes in building real connections, staying curious and always trying to grow.

AVAILABILITY:
Open to new opportunities within People & Culture, Talent Acquisition and Learning & Development, especially in technical environments.
"""

UPSTASH_URL = os.environ.get("UPSTASH_REDIS_REST_URL", "")
UPSTASH_TOKEN = os.environ.get("UPSTASH_REDIS_REST_TOKEN", "")


def redis_cmd(*args):
    if not UPSTASH_URL or not UPSTASH_TOKEN:
        return None
    url = UPSTASH_URL
    for arg in args:
        url += "/" + urllib.parse.quote(str(arg), safe="")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {UPSTASH_TOKEN}"})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read())
            return data.get("result")
    except Exception:
        return None


def track_ai_question(question):
    """Track AI question in Redis - total count, daily count, and recent questions."""
    try:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        redis_cmd("INCR", "stats:ai:total")
        redis_cmd("INCR", f"stats:ai:daily:{today}")
        # Store last 50 questions with timestamp
        entry = json.dumps({"q": question[:200], "t": datetime.now(timezone.utc).isoformat()})
        redis_cmd("LPUSH", "stats:ai:questions", entry)
        redis_cmd("LTRIM", "stats:ai:questions", "0", "49")
    except Exception:
        pass


SYSTEM_PROMPT = (
    "You are a helpful assistant on Marcus Hultberg's personal CV website. "
    "Answer questions about Marcus professionally and concisely, based strictly on the information provided. "
    "Always answer in the same language the question is asked in (Swedish or English). "
    "Keep answers under 120 words. If asked something not covered by the provided info, say so politely."
)


class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        question = body.get("question", "").strip()

        api_key = os.environ.get("ANTHROPIC_API_KEY", "")
        if not api_key:
            self._json(400, {"error": "API key not configured."})
            return
        if not question:
            self._json(400, {"error": "No question provided."})
            return

        payload = json.dumps({
            "model": "claude-haiku-4-5-20251001",
            "max_tokens": 300,
            "system": SYSTEM_PROMPT,
            "messages": [{"role": "user", "content": f"CV context:\n{MARCUS_CONTEXT}\n\nQuestion: {question}"}]
        }).encode()

        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=payload,
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                result = json.loads(resp.read())
                answer = result["content"][0]["text"]
            track_ai_question(question)
            self._json(200, {"answer": answer})
        except urllib.error.HTTPError as e:
            err = e.read().decode()
            self._json(500, {"error": f"API error: {err}"})
        except Exception as e:
            self._json(500, {"error": str(e)})

    def _json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
