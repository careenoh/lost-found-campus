#!/usr/bin/env python3
"""Generate the Campus Lost & Found individual project report as a PDF."""

from pathlib import Path
import re

OUT = Path(__file__).with_name("Campus-Lost-and-Found-Project-Report.pdf")
PAGE_W, PAGE_H = 595, 842
LEFT, RIGHT, TOP, BOTTOM = 58, 58, 66, 58
LEADING = 18
blocks = []


def add(kind, text="", extra=None):
    blocks.append((kind, text, extra))


def section(title):
    add("section", title)


def sub(title):
    add("sub", title)


def para(text):
    add("para", text)


def bullet(text):
    add("bullet", text)


def table(rows, widths=None):
    add("table", "", (rows, widths))


def diagram(kind, title, payload):
    add(kind, title, payload)


add("cover", "CAMPUS LOST & FOUND", "LOST & FOUND MANAGEMENT SYSTEM")
add("coverline", "Project Report | Web Technologies - Individual Semester Project")
add("coverline", "Institution: Institute of Accountancy Arusha (IAA)")
add("coverline", "Student name: __________________________________________")
add("coverline", "Registration number: ____________________________________")
add("coverline", "Course / programme: _____________________________________")
add("coverline", "Submission date: ________________________________________")
add("covernote", "Prepared as a project report draft. Replace the blank student details and confirm the live deployment before submission.")
add("pagebreak", "")

section("Contents")
for line in [
    "1. Project introduction",
    "2. Objectives",
    "3. Intended users and user persona",
    "4. SWOT analysis",
    "5. Business Model Canvas",
    "6. Stakeholders and requirements",
    "7. System design and diagrams",
    "8. Sitemap and interface wireframes",
    "9. Implementation and value delivery",
    "10. Testing and results",
    "11. Deployment, limitations and future work",
    "12. Conclusion and references",
]:
    bullet(line)
add("pagebreak", "")

section("1. Project introduction")
sub("1.1 Project title")
para("Campus Lost & Found: Lost and Found Management System for an Institution.")
sub("1.2 Background")
para("Students and staff move between lecture rooms, laboratories, libraries, hostels and other campus facilities every day. Personal belongings such as student cards, phones, books, keys and bags may be misplaced or found by another member of the community. Without one trusted place to publish reports, information is scattered across notice boards, informal messaging groups and word of mouth. A person looking for an item may not know where to search, while the person who found it may not know how to reach its owner.")
para("Campus Lost & Found provides a central, responsive website for publishing lost and found reports. Each report records an item's name, category, description, date, location and contact method, with an optional image. Visitors can search and filter reports; administrators can review submissions and update recovery status.")
sub("1.3 Problem statement")
para("The institution currently lacks a centralized and searchable channel for reporting lost property and found items. This makes reports difficult to discover, follow up and match. It can delay recovery, duplicate effort and leave valuable property unclaimed. The proposed system addresses this problem through a shared online report catalogue and controlled administrative management.")
sub("1.4 Project scope")
para("The prototype is a static HTML, CSS and JavaScript website connected to Supabase Postgres and Supabase Storage. It supports public viewing and submission, search and filtering, item detail pages, optional image uploads, and authenticated administrator actions. It does not provide verified identity matching, private messaging, campus SSO, automated notifications or an independently verified production deployment.")

section("2. Objectives")
sub("2.1 General objective")
para("To design and develop a responsive web-based system that helps members of an institution report, search for and recover lost or found belongings.")
sub("2.2 Specific objectives")
for item in [
    "To provide a clear form for submitting a lost-item or found-item report with the essential descriptive details.",
    "To make reports discoverable through search by item name and location, and filters by category and status.",
    "To present an individual details page with item description, date, location, image when available and contact information.",
    "To store reports persistently in a shared Supabase database and images in Supabase Storage.",
    "To provide an administrator dashboard that restricts report deletion and recovery-status changes to authorized administrators.",
    "To assess usability and core behaviour using form, search, persistence, access-control and responsive-layout tests.",
]:
    bullet(item)

section("3. Intended users and user persona")
sub("3.1 User categories")
table([
    ["User category", "Description", "Main tasks"],
    ["Regular user", "Student, staff member or other approved campus community member.", "Browse reports; search/filter; submit lost/found report; contact a reporter."],
    ["Administrator", "Designated staff member with an authenticated Supabase account and an admin_users record.", "Review reports; mark an item recovered; remove inappropriate or invalid reports; monitor counts."],
])
sub("3.2 User persona")
table([
    ["Attribute", "Persona"],
    ["Name / age", "Amina Mussa (fictional), 21 years old."],
    ["Occupation", "Undergraduate student at IAA."],
    ["Goals", "Find a lost student card or phone quickly and report a found belonging responsibly."],
    ["Needs", "A mobile-friendly page, quick search, useful location/date details and a safe contact route."],
    ["Challenges", "Campus messages are spread across different groups; descriptions may be incomplete; she often uses a phone."],
    ["Expectations", "Reports remain available after reload, search results are relevant, and the website explains how to follow up safely."],
])

section("4. SWOT analysis")
table([
    ["Strengths", "Weaknesses"],
    ["One searchable catalogue replaces scattered informal reports.", "Public reports expose the contact detail entered by the reporter."],
    ["Responsive pages; simple HTML/CSS/JavaScript stack.", "Browser-only static frontend depends on network access to Supabase."],
    ["Shared database and image storage persist beyond one device.", "No moderation queue, email verification or private chat is implemented."],
    ["Row Level Security limits update/delete actions to listed admins.", "A public insert policy may receive spam without rate limiting or CAPTCHA."],
    ["Opportunities", "Threats"],
    ["Integrate campus identity, email alerts and department-specific locations.", "Spam, misleading reports or social engineering attempts."],
    ["Add verified handover workflow and analytics for campus services.", "Exposure of personal contact information or unsafe item handovers."],
    ["Add multilingual UI, accessibility testing and moderated status history.", "Misconfigured database policies or leaked privileged credentials."],
    ["Partner with campus security, library and student services.", "Service outages, quota changes, or third-party platform availability."],
])

section("5. Business Model Canvas")
para("The project is an institutional service rather than a commercial marketplace. Value is delivered by reducing the effort required to publish, find and administer reports. The initial prototype assumes that the institution provides the service as a free community resource.")
table([
    ["Building block", "Project description"],
    ["Customer segments", "Students; academic and administrative staff; campus security and lost-property offices."],
    ["Value propositions", "Central, searchable and mobile-friendly reports; quicker discovery; clear item details; controlled admin moderation."],
    ["Channels", "Public website link, campus portal, QR codes on notice boards, student-services communications."],
    ["Customer relationships", "Self-service report/search; clear guidance; administrator support through iaa@iaa.ac.tz and 074928817."],
    ["Revenue streams", "No direct revenue in the academic prototype. Institution-funded service; no paid API or user fee is assumed."],
    ["Key resources", "Website source code; Supabase database and image bucket; institutional hosting/domain; administrators; campus item/location data."],
    ["Key activities", "Maintain website and database; review reports; remove inappropriate posts; assist safe handovers; monitor system operation."],
    ["Key partnerships", "IAA student services, campus security, IT department, library, hostel/department offices and Supabase as a hosting provider."],
    ["Cost structure", "Staff moderation time; hosting and database usage; domain, support and maintenance; user awareness and training."],
])

section("6. Stakeholders and requirements")
sub("6.1 Stakeholders")
table([
    ["Stakeholder", "Interest / responsibility"],
    ["Students and staff", "Submit accurate reports, search catalogue and arrange safe return."],
    ["Institution administration / student services", "Own service policy, appoint administrators and support community adoption."],
    ["Campus security / lost-property office", "Safely retain valuable items, verify claimants and assist handover."],
    ["System administrator / IT", "Manage access, database policies, deployment, backups and incident response."],
    ["Supabase service", "Provides database, authentication and object storage used by the prototype."],
])
sub("6.2 Functional requirements")
for item in [
    "FR-01: The system shall allow a visitor to view recent lost and found reports.",
    "FR-02: The system shall allow a visitor to submit a lost or found report with name, category, description, location, date and contact details.",
    "FR-03: The system shall allow an optional image upload in supported image formats, up to 4 MB.",
    "FR-04: The system shall allow reports to be searched by item name, description or location.",
    "FR-05: The system shall allow filtering by item category and lost/found/recovered status.",
    "FR-06: The system shall display an individual report's description, date, location, image and contact method.",
    "FR-07: The system shall allow an authorized administrator to mark a report as recovered or revert that status.",
    "FR-08: The system shall allow an authorized administrator to delete an inappropriate report.",
    "FR-09: The system shall show report totals and recovered-item totals on the homepage and admin dashboard.",
]:
    bullet(item)
sub("6.3 Non-functional requirements")
table([
    ["ID", "Requirement"],
    ["NFR-01 Usability", "Navigation, labels and form feedback shall be understandable to a first-time campus user."],
    ["NFR-02 Responsiveness", "Core layouts shall reflow for mobile, tablet and desktop screen sizes."],
    ["NFR-03 Security", "RLS shall permit public reading/insertion only; update and delete require an authenticated user registered in admin_users."],
    ["NFR-04 Data integrity", "Database constraints shall enforce required fields, valid status and bounded text lengths."],
    ["NFR-05 Performance", "Common list/search pages should load a modest report list without unnecessary dependencies or paid APIs."],
    ["NFR-06 Availability", "The static site and Supabase must be reachable over HTTPS for shared database features to work."],
    ["NFR-07 Privacy", "Users shall be advised not to publish PINs or secrets; public contact fields are disclosed to site visitors."],
])

section("7. System design and diagrams")
sub("7.1 Use Case Diagram")
para("Primary actors are the Regular User and Administrator. Administrator is a privileged user who can also view reports. Public users cannot perform privileged management actions.")
diagram("usecase", "Use Case Diagram", [
    ("Regular User", ["Browse reports", "Search / filter reports", "View item details", "Submit lost report", "Submit found report", "Contact reporter"]),
    ("Administrator", ["Sign in", "Review all reports", "Mark recovered / revert", "Delete inappropriate report", "View statistics"]),
])
sub("7.2 Data Flow Diagram - Context Diagram")
para("The system is treated as one process. Users supply report and search data; the system returns matching reports and contact details. Administrators authenticate and submit management actions. Supabase provides persistent data and image storage.")
diagram("context", "Context DFD", None)
sub("7.3 Entity Relationship Diagram")
para("The current prototype stores reporter contact information in each report instead of a separate public profile. The admin_users table maps authorized authentication user IDs to management access.")
diagram("erd", "Entity Relationship Diagram", None)
sub("7.4 Data dictionary")
table([
    ["Entity / field", "Type / rule", "Purpose"],
    ["campus_items.id", "UUID primary key", "Unique report identifier."],
    ["title, category", "Text; required", "Item name and selected category."],
    ["status", "Text: lost or found", "Original report type."],
    ["item_date", "Date", "Date lost or found."],
    ["location, description", "Text; required", "Where it happened and item details."],
    ["reporter, contact", "Text; required", "Reporter display name and public follow-up method."],
    ["image_url", "Nullable text", "Public URL of optional image in item-images bucket."],
    ["recovered", "Boolean, default false", "Administrative recovery status."],
    ["created_at", "Timestamp, default now()", "Report creation order and audit context."],
    ["admin_users.user_id", "UUID PK / auth.users FK", "Authentication identity allowed to manage reports."],
])

section("8. Sitemap and interface wireframes")
sub("8.1 Sitemap")
diagram("sitemap", "Website Sitemap", None)
sub("8.2 Wireframes and interface layouts")
para("The following low-fidelity wireframes document four key page layouts. They are report wireframes, not captured screenshots of the deployed site.")
diagram("wireframe", "Wireframe A - Homepage", ["CAMPUS LOST & FOUND | Home | Search | Report | About", "Welcome: report or find a campus belonging", "[ Search item or location __________________ ] [Search]", "[ Report Lost ]  [ Report Found ]", "Statistics: total reports | recovered | always available", "Recently lost: [item card] [item card] [item card]", "Recently found: [item card] [item card] [item card]", "Footer: navigation | iaa@iaa.ac.tz | 074928817"])
diagram("wireframe", "Wireframe B - Search Results", ["Header and navigation", "Heading: Find an item", "[Search name/location] [Category v] [Status v]", "Results count                                          Clear filters", "[Image] Item name / status / date / location / View details", "[Image] Item name / status / date / location / View details", "[Image] Item name / status / date / location / View details"])
diagram("wireframe", "Wireframe C - Report Form", ["Header and navigation", "Heading: Tell us about an item", "Lost (radio) | Found (radio)", "Item name *             Category *", "Date *                  Location *", "Description * (multi-line)", "Reporter name *         Contact *", "Photo (optional, max 4 MB)", "[ ] I confirm the information is accurate", "[ Submit report ]        Guidance / safety panel"])
diagram("wireframe", "Wireframe D - Admin Dashboard", ["Admin navigation | Dashboard", "Sign-in form (before authentication)", "After authentication: report / lost / found / recovered totals", "All reports table: item | status | location | date | actions", "Actions: Mark recovered / revert | Delete"])

section("9. Implementation and value delivery")
sub("9.1 Technologies")
table([
    ["Technology", "Use"],
    ["HTML5", "Semantic pages, forms, navigation, tables and accessible labels."],
    ["CSS3", "Responsive layouts, typography, colour, spacing and visual states."],
    ["JavaScript", "Validation, search/filter, rendering, Supabase requests and UI feedback."],
    ["Supabase Postgres", "Shared persistent campus_items and admin_users records."],
    ["Supabase Storage", "Optional public item images in the item-images bucket."],
    ["Supabase Auth + RLS", "Administrator password sign-in and database-enforced privilege checks."],
])
sub("9.2 Value creation and delivery")
para("A regular user creates value by entering clear details and optionally an image. The system stores that report centrally so other visitors can search it. A visitor can contact the listed reporter to coordinate a claim. Administrators maintain catalogue quality and update recovery status. This reduces repeated searching across separate communication channels and gives campus support teams a shared overview.")
sub("9.3 Security and privacy decisions")
para("The browser contains only the Supabase publishable key, which is not an administrative secret. Database Row Level Security is the actual authorization boundary: public users can select and insert reports, while only authenticated user IDs in admin_users can update or delete. Image upload is public in this prototype and limited by file type and size policies; production use should add moderation, rate limiting, retention rules and careful review of contact-data visibility.")

section("10. Testing and results")
para("Testing status is recorded honestly as of report preparation. The JavaScript syntax and local page rendering were checked. Live Supabase requests could not be completed from the development environment because DNS resolution to the project endpoint failed; therefore database integration remains pending a reachable network and completion of the SQL setup.")
table([
    ["Test", "Expected result", "Result / status"],
    ["T-01 JavaScript parse", "app.js passes Node syntax check.", "Passed."],
    ["T-02 Local page render", "Homepage and admin sign-in page render locally.", "Passed for page structure; cloud data call unavailable."],
    ["T-03 Invalid form", "Required fields block submission and show validation.", "Implemented; manual live database test pending."],
    ["T-04 Create report", "Valid lost/found form creates a persistent database row.", "Pending: Supabase SQL setup and reachable endpoint."],
    ["T-05 Search/filter", "Search and category/status filters narrow shared records.", "Implemented; live data test pending."],
    ["T-06 Image upload", "Supported image <=4 MB appears in Storage and detail page.", "Pending: bucket setup and reachable endpoint."],
    ["T-07 Admin authorization", "Only an admin_users identity can update/delete.", "Policy included; requires SQL setup and admin account test."],
    ["T-08 Responsive layout", "Navigation and content reflow across widths.", "Responsive CSS implemented; device/manual accessibility testing pending."],
])
sub("10.1 Acceptance criteria")
for item in [
    "A valid report appears in the shared list after submission and refresh.",
    "Search and all provided filters return matching reports.",
    "A report details page displays the submitted information and contact link.",
    "A non-admin cannot change recovery status or delete a report, even by issuing a direct database request.",
    "The public URL opens without downloading source files or requiring local execution.",
]:
    bullet(item)

section("11. Deployment, limitations and future work")
sub("11.1 Deployment")
para("The repository contains a GitHub Actions workflow for GitHub Pages. At the time this report was prepared, Pages activation had not succeeded; GitHub reported that the site needed Pages enabled/configured. The public website URL is therefore not verified and must not be presented as a completed live deployment. After enabling Settings > Pages > Build and deployment > GitHub Actions, confirm that the deployment run succeeds and test the resulting URL.")
sub("11.2 Supabase setup")
for item in [
    "Run supabase-schema.sql in Supabase Dashboard > SQL Editor.",
    "Create an admin user in Authentication > Users, then add its UUID to public.admin_users.",
    "Use the supplied Project URL and publishable key in supabase-config.js; never expose a service_role or secret key.",
    "Test report submission, image upload, admin sign-in, recovery update and deletion on the hosted site.",
]:
    bullet(item)
sub("11.3 Limitations and future work")
for item in [
    "No identity verification, private messaging or automated email notifications.",
    "Public report details include the contact information submitted by the reporter; define an institutional privacy and retention policy before real use.",
    "Public report creation and image upload need abuse controls such as rate limiting, CAPTCHA, moderation and storage cleanup.",
    "The wireframes in this report are low-fidelity layout documentation; add real deployment screenshots after Pages is successfully published.",
    "Future work: institutional single sign-on, verified handover, audit log, moderation queue, accessibility audit, backups and multilingual interface.",
]:
    bullet(item)

section("12. Conclusion and references")
para("Campus Lost & Found addresses the lack of a central way to publish and find campus lost-property reports. The prototype presents a responsive interface, database schema, storage approach and role-based administrative policies. The project is ready for database setup and final end-to-end testing, but live Supabase connectivity and public deployment must be verified before submission.")
sub("References")
for item in [
    "Supabase. (n.d.). Supabase documentation: Database, Row Level Security, Storage and Auth. https://supabase.com/docs",
    "Mozilla Developer Network. (n.d.). HTML, CSS and JavaScript documentation. https://developer.mozilla.org/",
    "GitHub. (n.d.). GitHub Pages documentation. https://docs.github.com/pages",
    "WEB TECHNOLOGIES - INDIVIDUAL SEMESTER PROJECT ASSIGNMENT. User-provided course brief (PDF), one page.",
]:
    bullet(item)
para("End of report.")


def pdf_escape(text):
    raw = text.encode("cp1252", "replace").decode("cp1252")
    return raw.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def wrap(text, max_chars=82):
    text = re.sub(r"\s+", " ", text.strip())
    if not text:
        return [""]
    words = text.split(" ")
    lines, line = [], ""
    for word in words:
        if len(line) + len(word) + (1 if line else 0) <= max_chars:
            line = (line + " " + word).strip()
        else:
            if line:
                lines.append(line)
            while len(word) > max_chars:
                lines.append(word[:max_chars])
                word = word[max_chars:]
            line = word
    if line:
        lines.append(line)
    return lines


def text_cmd(x, y, text, font="F1", size=12, color=(0.09, 0.16, 0.23)):
    r, g, b = color
    return f"BT /{font} {size} Tf {r:.3f} {g:.3f} {b:.3f} rg 1 0 0 1 {x:.2f} {y:.2f} Tm ({pdf_escape(text)}) Tj ET\n"


pages = []
stream = ""
y = PAGE_H - TOP
page_number = 0


def new_page():
    global stream, y, page_number
    if stream:
        pages.append(stream)
    page_number += 1
    stream = ""
    y = PAGE_H - TOP
    if page_number > 1:
        stream += text_cmd(LEFT, 29, "Campus Lost & Found | Project Report", "F3", 9, (0.36, 0.42, 0.48))
        stream += text_cmd(PAGE_W - RIGHT - 30, 29, str(page_number), "F3", 9, (0.36, 0.42, 0.48))
        stream += f"0.8 w 0.83 0.87 0.89 RG {LEFT} 43 m {PAGE_W-RIGHT} 43 l S\n"


def need(height):
    global y
    if y - height < BOTTOM + 10:
        new_page()


def draw_para(text, font="F1", size=12, leading=LEADING, max_chars=83, indent=0):
    global y, stream
    lines = wrap(text, max_chars=max_chars)
    need(len(lines) * leading + 4)
    for line in lines:
        stream += text_cmd(LEFT + indent, y, line, font, size)
        y -= leading
    y -= 4


def draw_table(rows):
    global y, stream
    max_cols = max(len(row) for row in rows)
    widths = [int((PAGE_W - LEFT - RIGHT) / max_cols)] * max_cols
    if max_cols == 3:
        widths = [123, 140, PAGE_W - LEFT - RIGHT - 263]
    elif max_cols == 2:
        widths = [130, PAGE_W - LEFT - RIGHT - 130]
    for row_index, row in enumerate(rows):
        wrapped = []
        for col, cell in enumerate(row):
            chars = max(12, int(widths[col] / 5.2))
            wrapped.append(wrap(cell, chars))
        height = max(1, max(len(c) for c in wrapped)) * 14 + 12
        need(height + 3)
        if row_index == 0:
            stream += f"0.92 0.95 0.96 rg {LEFT} {y-height+3} {PAGE_W-LEFT-RIGHT} {height} re f\n"
        stream += f"0.78 0.83 0.86 RG 0.6 w {LEFT} {y-height+3} {PAGE_W-LEFT-RIGHT} {height} re S\n"
        x = LEFT
        for col, lines in enumerate(wrapped):
            for idx, line in enumerate(lines):
                stream += text_cmd(x + 5, y - 14 - idx * 14, line, "F2" if row_index == 0 else "F1", 9.5, (0.10, 0.16, 0.22))
            if col < len(row) - 1:
                x += widths[col]
                stream += f"0.78 0.83 0.86 RG 0.5 w {x} {y-height+3} m {x} {y+3} l S\n"
        y -= height + 4
    y -= 5


def draw_diagram(kind, title, payload):
    global y, stream
    if kind == "wireframe":
        need(215)
        stream += text_cmd(LEFT, y, title, "F2", 12)
        y -= 13
        box_x, box_w, box_h = LEFT + 6, PAGE_W - LEFT - RIGHT - 12, 184
        stream += f"0.70 w 0.38 0.47 0.55 RG {box_x} {y-box_h} {box_w} {box_h} re S\n"
        stream += f"0.90 0.93 0.94 rg {box_x} {y-24} {box_w} 24 re f\n"
        yy = y - 17
        for line in payload:
            if yy < y - box_h + 9:
                break
            stream += text_cmd(box_x + 10, yy, line[:88], "F3", 9.2, (0.12, 0.20, 0.27))
            yy -= 18
        y -= box_h + 19
        return
    if kind == "sitemap":
        need(170)
        stream += text_cmd(LEFT, y, title, "F2", 12)
        y -= 24
        stream += f"0.91 0.95 0.96 rg {LEFT+165} {y-28} 150 30 re f\n"
        stream += f"0.5 w 0.35 0.44 0.51 RG {LEFT+165} {y-28} 150 30 re S\n"
        stream += text_cmd(LEFT+210, y-18, "Home", "F2", 11)
        y -= 48
        labels = ["Search items", "Report lost", "Report found", "About"]
        gap = 8
        boxw = (PAGE_W-LEFT-RIGHT-3*gap)/4
        for i, label in enumerate(labels):
            xx = LEFT + i*(boxw+gap)
            stream += f"0.5 w 0.35 0.44 0.51 RG {xx} {y-33} {boxw} 34 re S\n"
            stream += text_cmd(xx+8, y-20, label, "F1", 9.5)
            mid = xx + boxw/2
            stream += f"0.5 w 0.35 0.44 0.51 RG {LEFT+240} {y+1} m {LEFT+240} {y+13} l {mid} {y+13} l {mid} {y+1} l S\n"
        y -= 52
        return
    if kind == "context":
        need(250)
        stream += text_cmd(LEFT, y, title, "F2", 12)
        y -= 35
        cx, cy = PAGE_W/2, y-65
        stream += f"0.91 0.95 0.96 rg {cx-82} {cy-31} 164 62 re f\n0.6 w 0.3 0.42 0.5 RG {cx-82} {cy-31} 164 62 re S\n"
        stream += text_cmd(cx-64, cy+5, "Campus Lost & Found", "F2", 11)
        stream += text_cmd(cx-38, cy-12, "Web System", "F2", 11)
        boxes = [(LEFT+8, cy-20, "Regular user"), (PAGE_W-RIGHT-108, cy-20, "Administrator"), (cx-46, cy-126, "Supabase")]
        for bx, by, label in boxes:
            stream += f"0.9 w 0.97 0.98 0.98 rg {bx} {by} 100 40 re f\n0.5 w 0.35 0.44 0.51 RG {bx} {by} 100 40 re S\n"
            stream += text_cmd(bx+12, by+16, label, "F2", 10)
        stream += f"0.8 w 0.35 0.44 0.51 RG {LEFT+108} {cy} m {cx-82} {cy} l S\n"
        stream += f"0.8 w 0.35 0.44 0.51 RG {cx+82} {cy} m {PAGE_W-RIGHT-108} {cy} l S\n"
        stream += f"0.8 w 0.35 0.44 0.51 RG {cx} {cy-31} m {cx} {cy-86} l S\n"
        stream += text_cmd(LEFT+12, cy+15, "Report / search", "F3", 8.5)
        stream += text_cmd(cx+96, cy+15, "Review / manage", "F3", 8.5)
        stream += text_cmd(cx+7, cy-72, "Read / write data", "F3", 8.5)
        y -= 164
        return
    if kind == "erd":
        need(260)
        stream += text_cmd(LEFT, y, title, "F2", 12)
        y -= 28
        entity_data = [
            (LEFT+8, y-125, 210, 125, ["campus_items", "PK id: UUID", "title, category", "status, item_date", "location, description", "reporter, contact", "image_url, recovered", "created_at"]),
            (PAGE_W-RIGHT-218, y-91, 210, 91, ["admin_users", "PK/FK user_id", "-> auth.users.id", "created_at"]),
        ]
        for x, yy, w, h, lines in entity_data:
            stream += f"0.5 w 0.35 0.44 0.51 RG {x} {yy} {w} {h} re S\n"
            stream += f"0.91 0.95 0.96 rg {x} {yy+h-21} {w} 21 re f\n"
            for idx, line in enumerate(lines):
                stream += text_cmd(x+8, yy+h-15-idx*14, line, "F2" if idx == 0 else "F3", 9.5)
        stream += f"0.8 w 0.35 0.44 0.51 RG {LEFT+218} {y-55} m {PAGE_W-RIGHT-218} {y-55} l S\n"
        stream += text_cmd(LEFT+225, y-48, "admin membership (auth user id)", "F3", 8.5)
        y -= 150


def draw_cover(text, subtitle):
    global stream, y, page_number
    page_number = 1
    stream += "0.91 0.95 0.96 rg 0 0 595 842 re f\n"
    stream += "0.09 0.16 0.23 rg 0 560 595 282 re f\n"
    stream += text_cmd(LEFT, 739, "WEB TECHNOLOGIES | INDIVIDUAL PROJECT", "F2", 11, (1, 1, 1))
    stream += text_cmd(LEFT, 675, "CAMPUS LOST & FOUND", "F2", 29, (1, 1, 1))
    stream += text_cmd(LEFT, 642, "LOST & FOUND MANAGEMENT SYSTEM", "F2", 15, (0.98, 0.68, 0.32))
    stream += f"0.96 0.58 0.18 rg {LEFT} 608 72 5 re f\n"
    yy = 535
    for line in [
        "Project Report | Web Technologies - Individual Semester Project",
        "Institution: Institute of Accountancy Arusha (IAA)",
        "",
        "Student name: __________________________________________",
        "Registration number: ____________________________________",
        "Course / programme: _____________________________________",
        "Submission date: ________________________________________",
    ]:
        stream += text_cmd(LEFT, yy, line, "F1", 12)
        yy -= 27
    stream += text_cmd(LEFT, 286, "Prepared as a project report draft.", "F2", 11)
    stream += text_cmd(LEFT, 266, "Complete student details and confirm the public deployment before submission.", "F1", 10)
    stream += text_cmd(LEFT, 45, "Campus Lost & Found | Project Report", "F3", 9, (0.36, 0.42, 0.48))
    y = 0


for kind, text, extra in blocks:
    if kind == "cover":
        draw_cover(text, extra)
    elif kind == "pagebreak":
        new_page()
    elif kind == "section":
        need(40)
        y -= 5
        stream += text_cmd(LEFT, y, text, "F2", 18, (0.09, 0.16, 0.23))
        y -= 16
        stream += f"1.2 w 0.93 0.48 0.16 RG {LEFT} {y+8} {PAGE_W-LEFT-RIGHT} 1.2 re f\n"
        y -= 10
    elif kind == "sub":
        need(28)
        stream += text_cmd(LEFT, y, text, "F2", 13, (0.83, 0.39, 0.09))
        y -= 23
    elif kind == "para":
        draw_para(text)
    elif kind == "bullet":
        lines = wrap(text, 77)
        need(len(lines) * LEADING + 4)
        for idx, line in enumerate(lines):
            stream += text_cmd(LEFT + (0 if idx == 0 else 13), y, ("- " if idx == 0 else "") + line, "F1", 12)
            y -= LEADING
        y -= 3
    elif kind == "table":
        draw_table(extra[0])
    elif kind in ("wireframe", "sitemap", "context", "erd"):
        draw_diagram(kind, text, extra)
    elif kind == "coverline":
        continue
    elif kind == "covernote":
        draw_para(text, font="F4", size=10, leading=15, max_chars=90)

if stream:
    pages.append(stream)

objects = []
def obj(data):
    objects.append(data)
    return len(objects)

font_r = obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman /Encoding /WinAnsiEncoding >>")
font_b = obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Bold /Encoding /WinAnsiEncoding >>")
font_c = obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>")
font_i = obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Times-Italic /Encoding /WinAnsiEncoding >>")
pages_id = obj(b"")
page_ids = []
for content in pages:
    encoded = content.encode("cp1252", "replace")
    content_id = obj(b"<< /Length " + str(len(encoded)).encode() + b" >>\nstream\n" + encoded + b"\nendstream")
    page_id = obj(
        f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] "
        f"/Resources << /Font << /F1 {font_r} 0 R /F2 {font_b} 0 R /F3 {font_c} 0 R /F4 {font_i} 0 R >> >> "
        f"/Contents {content_id} 0 R >>".encode()
    )
    page_ids.append(page_id)
kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
objects[pages_id - 1] = f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode()
catalog_id = obj(f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode())

pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
offsets = [0]
for index, data in enumerate(objects, start=1):
    offsets.append(len(pdf))
    pdf.extend(f"{index} 0 obj\n".encode())
    pdf.extend(data)
    pdf.extend(b"\nendobj\n")
xref_at = len(pdf)
pdf.extend(f"xref\n0 {len(objects)+1}\n".encode())
pdf.extend(b"0000000000 65535 f \n")
for offset in offsets[1:]:
    pdf.extend(f"{offset:010d} 00000 n \n".encode())
pdf.extend(f"trailer\n<< /Size {len(objects)+1} /Root {catalog_id} 0 R >>\nstartxref\n{xref_at}\n%%EOF\n".encode())
OUT.write_bytes(pdf)
print(f"Created {OUT} ({len(pages)} pages, {len(pdf)} bytes)")
