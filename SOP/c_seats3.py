from lib import Chapter, path, chip

# =====================================================================  08 NATIONAL EXCO
EX = Chapter(
    "national-exco", "8", "National Exco",
    "The four org-wide leadership seats: CEO, COO, CFO and CGO. All four hold the same access and the same acts, "
    "apart from a short CEO-only list and editing the Operations Hub. This chapter is what all four share.",
    card=[
        ("Seats", "CEO · COO · CFO · CGO. Each moves only by <b>Resolution</b>."),
        ("Reach", "Every hub across every branch and Department. Super Admin by default and permanently."),
        ("Yours alone as Exco", "Assigning every seat · granting or revoking Super Admin · adding branches and Departments · deleting an account · Mission &amp; vision, Strategy, Pillars · Announcements."),
        ("Shared with the General Liaison", "The Users hub · the books · the Meetings record (as backstop) · publishing Projects to funders."),
        ("Backstop over", "Every branch-level and Project-level power, Department trackers, Content Requests, Action Points and Events."),
        ("Dashboard carries", "Whatever is named to your seat (Chapters 9–12) · Action Points · Feature ideas while Tech has no Head."),
    ])
EX.toc_note = "Seats and access · branches and Departments · the ladder · Announcements · backstop powers · funders"
EX.h2("People and access (Users hub)")
EX.proc("Assign or hand over a seat", who="Any Exco seat",
        steps=[f"Open {path('Users', 'User approval')}, Approved tab, and find the person.",
               "Flip the <b>seat</b> switch. Every seat has one holder, so giving a seat that is already held names its current holder and takes it off them: a <b>handover</b>, never a second holder.",
               "For a <b>Department Head</b>, assign the seat here. The General Liaison files the MOU record separately.",
               "For an <b>Exco seat</b> or <b>Advisory board</b> membership, raise a Resolution instead (Chapter 9). The Users hub refuses those moves by any other route."])
EX.proc("Grant or revoke Super Admin", steps=["Find the person in the Approved tab.", "Flip the <b>Super Admin</b> switch. It gives read access to everything except the Meetings page and the Users hub, and no edit rights.",
                                             "Grant it to seats with organisation-wide responsibility, or to a member who maintains the site. The Tech Head holds it by seat."])
EX.proc("Delete an account", when="A genuine last resort. Graduating is never a reason",
        steps=["Consider deactivation first. That belongs to the person's Branch Management, or the General Liaison if they are branchless, and is reversible.",
               "Flip the <b>delete</b> switch. The account is gone for good and cannot be restored.",
               "It is recorded on the <b>Deleted</b> tab: who, when and by whom."],
        notes=["Deletion is not a ban. The person may ask for access again like anyone else. To refuse someone, reject their request with a reason."])
EX.proc("Invite someone, answer a request, create a Save7 address",
        steps=["Invite and answer requests exactly as the General Liaison does (Procedures 7.6 and 7.7).",
               "Any Exco member may <b>create a Save7 address</b> from the Operations Hub for an approved request from a personal address. The COO is in charge of this."])

EX.h2("The organisation's structure")
EX.proc("Add, edit or delete a branch",
        steps=[f"Open {path('Operations Hub', 'Branches')}.",
               "Add a branch (a university chapter), edit it, or delete it outright. No admin status confers this; it is Exco's alone.",
               "Set its <b>active / inactive</b> status to show momentum. An inactive branch is still fully editable; it just needs a push."])
EX.proc("Add a Department",
        steps=[f"Open the {path('Departments Hub')} directory and add the Department. It needs only a <b>name</b>.",
               "It arrives with <i>No Head yet</i>. Assign a Head in the Users hub and author their MOU directly.",
               "Mark it <b>under construction</b> if its hub is not built, and lift the mark when it is. Only Exco do this."],
        notes=["Departments are <b>never removed</b>. Fix a mistaken add by renaming it. Dropping a Department is a restructure decided off the platform."])

EX.h2("The ladder and the whole organisation")
EX.proc("Write the Mission &amp; vision, the Strategy and the Pillars",
        steps=[f"Open {path('OKRs Hub')}.",
               "Edit the <b>Mission &amp; vision</b> in place. It is one statement and is never kept in versions.",
               "To start a new chapter, declare a new <b>Season</b> and write its <b>Strategy</b>. Past Seasons stay visible and editable; the latest is marked current.",
               "Define the <b>Pillars</b> from both. Revise them in place. <b>Retire</b> one to archive it: new Objectives cannot choose it, but existing ones keep it."],
        notes=["A Season scopes only the Strategy. Nothing beneath it rolls over, closes or is archived when a Season changes."])
EX.proc("Put an Objective on ice, or author one on any unit",
        steps=["Author Objectives onto the nation, any branch or any Department. Each must stand on exactly one Pillar.",
               "Ice an Objective (yours or anyone's) with a short reason. It and its Key Results leave current views for the <b>on-ice page</b>. Thaw it to bring it back."])
EX.proc("Publish an Announcement",
        steps=["Write the notice and set its <b>expiry</b>.",
               "It appears in <i>Announcements</i> on every member's Dashboard until it expires. It is never a duty. If you need something done, raise an Action Point with an owner instead."],
        notes=["Announcements are org-wide only, and nothing is sent anywhere."])

EX.h2("Sign-offs, meetings and backstop")
EX.ul([
    "<b>MOUs.</b> You author Department Head MOUs directly, and review and sign off Project Lead MOUs that the General Liaison routes to you, offline.",
    "<b>Meetings.</b> Your weekly meeting is the only one the platform records. You read every Meeting and the whole Action Point tracker, may log a Meeting yourself as backstop, and may tick any Action Point done.",
    "<b>Advisory board invites.</b> Any of you may invite an Advisory board member to a meeting; the General Liaison routes the invitation.",
    "<b>Projects.</b> You may edit any Project's eligibility, status, overview, tracker and ladder, and write to its log. You alone may <b>remove a Project Lead</b> with no successor, <b>reopen</b> an ended Project to correct a mistake, or <b>delete</b> a Project created by mistake (its MOU returns to unused).",
    "<b>Departments.</b> You write their trackers as backstop, answer Content Requests, decide Feature ideas while Tech has no Head, and remove co-heads. You do <b>not</b> admit members in a Head's place.",
    "<b>Funders.</b> With the General Liaison, give funders their sign-ins and choose which Projects are published to them. Nothing from your meetings ever reaches a funder.",
    "<b>Finance.</b> All four seats write the books alike (Chapter 11). Being a bank <b>co-signatory</b> belongs to the person, not the seat, and Exco grant or withdraw it.",
])
EX.box("watch", "When the CEO seat is vacant", "The CEO's own acts fall to the remaining Exco acting together. The exception is approving a Resolution, which waits for the new CEO, except the Resolution appointing them. There is no deputy and no second-in-line.")
EX.routine(["Clear what is named to your seat in Workflow.", "Read the week's Meeting and your Action Points.", "Keep the Season's Strategy and the Pillars true.",
            "Post Announcements with an expiry.", "Answer requests and seat changes in Users.", "Act as backstop where a Lead or Head is missing."])

# =====================================================================  09 CEO
CEO = Chapter(
    "ceo", "9", "CEO",
    "The Exco seat with the greatest authority. You hold everything in Chapter 8, plus a short list of acts that are yours alone. "
    "Most of what makes the CEO the CEO happens off the platform.",
    card=[
        ("Yours alone", "Approving a Resolution · returning an Advisory board member from Observing to Advising · naming a successor when stepping down."),
        ("Shared with the COO and General Liaison", "Editing the Operations Hub's own content, and being an Event backstop."),
        ("Dashboard carries", "Resolutions awaiting approval · branch reports you have not opened."),
        ("Shown", "First, and labelled, wherever the Exco seats are listed."),
    ])
CEO.toc_note = "Approving Resolutions · Advisory board · stepping down and succession"
CEO.h2("Resolutions")
CEO.p("A Resolution is a formal decision of National Exco that <b>moves a seat at the top of the organisation</b>. The list is closed: appointing, removing or stepping down an Exco member; placing someone on the Advisory board or taking them off; a CEO stepping down (optionally naming a successor); removing a CEO who will not step down; and appointing a CEO where none was named.")
CEO.flow([("Draft", "raised by an Exco seat, the GL or the person concerned"), ("Awaiting approval", "on the CEO's Dashboard; never lapses"),
          ("Approved", "the seat moves at once"), ("or Rejected", "with a reason"), ("or Withdrawn", "")])
CEO.proc("Approve or reject a Resolution", when="<i>Resolutions awaiting approval</i> is in your Workflow",
         steps=["Open it from your Dashboard. Read its kind, the person and seat it concerns, who raised it and when, and the written <b>reason</b>.",
                "Any deliberation happens in the room. The record states the outcome.",
                "<b>Approve</b> it: the seat moves the moment you approve. Or <b>reject</b> it with a reason."],
         notes=["An approved Resolution is never edited. Only a later Resolution reverses it.",
                "Its outcome is read by everyone who reads the Operations Hub. Its reason is read by Exco, the General Liaison, the Advisory board and the person it concerns, but not by Super Admins."])
CEO.proc("Raise a Resolution", who="Any Exco seat, the General Liaison, or the person it concerns",
         steps=[f"Open {path('Operations Hub', 'Compliance', 'Resolutions')}.", "Start a Resolution: its kind, the person it concerns (one person per Resolution), the seats it moves, and a written reason.",
                "Cite the Agenda Point it was taken under, if any.", "Send it for approval."])

CEO.h2("Your other own acts")
CEO.proc("Return an Advisory board member to Advising",
         steps=["A member who stepped themselves down to Observing asks to return.", "Return them to <b>Advising</b>. Only the CEO can do this."])
CEO.proc("Step down, and name a successor",
         steps=["Raise a Resolution for your own stepping down. You approve it yourself.",
                "Name your successor in it if you wish. Naming one installs them, and reaches only the CEO seat.",
                "Combine it with joining the Advisory board in the same Resolution if that is intended."],
         notes=["If no successor is named, the remaining Exco appoint the next CEO by Resolution.",
                "A CEO who will not go is removed by a Resolution approved by a <b>majority of the filled remaining Exco seats, never fewer than two</b>. This is the one Resolution the CEO does not approve."])
CEO.ul(["You open every <b>branch report</b> as it lands on your Dashboard, alongside the COO.",
        "You may approve an SOP, though the duty is the COO's.",
        "Being the CEO does not make you the only person who assigns seats, adds branches or deletes accounts. All four seats hold those equally."])

# =====================================================================  10 COO
COO = Chapter(
    "coo", "10", "COO",
    "The Operations Managers report to you, and the Operations Hub is yours: where Save7 keeps track of its people, "
    "its branches and its paperwork.",
    card=[
        ("Owner of", "The <b>Operations Hub</b>. You edit its content with the CEO and the General Liaison."),
        ("Line", "Each branch's Operations Manager reports to you."),
        ("Named duties", "Approving submitted SOPs and Agreement drafts · chasing Agreements past renewal · creating Save7 addresses."),
        ("Dashboard carries", "SOPs and Agreement drafts awaiting approval (one card each) · Agreements past their renewal date (red) · branch reports not yet opened."),
    ])
COO.toc_note = "The Operations Hub map · SOP and Agreement approvals · renewals · branch reports · national Events"
COO.h2("The Operations Hub, page by page")
COO.table(["Page", "What it holds", "Who reads it"], [
    ["Volunteers", "The <b>master volunteer tracker</b>: one row per volunteer with branch, seats, Departments, Projects, Project Lead status, Last seen, Last sign-in and Activity. Filter by onboarding stage and Activity band. Rows open the person's Profile and carry the switches each reader owns.", "Exco, General Liaison, Advisory board, Super Admins, every Branch Management seat, Department Heads. <b>Not</b> Project Leads."],
    ["Branches", "One row per branch: its Branch Management, active/inactive, volunteer count, how many await acceptance, and the latest branch report with its date.", "Everyone who reads the hub."],
    ["Events", "The nation's Events, put on here, and a list of every Event in the organisation for the backstop.", "Everyone who reads the hub."],
    ["SOPs", "Every published SOP.", "Everyone who reads the hub."],
    ["Compliance &rsaquo; Resolutions", "The register, newest first, filterable by person and kind.", "Outcomes: hub readers. Reasons: Exco, GL, Advisory board, the person."],
    ["Compliance &rsaquo; Agreements", "Signed Agreements grouped by partner, with drafts <i>Not yet signed</i>, ended and abandoned ones.", "Everyone who reads the hub, signed copies included."],
    ["Compliance &rsaquo; MOUs", "Every signed MOU record: code, holder, kind, sign-off date, the Project it became.", "The list: hub readers. Signed copies: those named."],
    ["Compliance &rsaquo; Templates", "MOU templates, the SOP template, indemnity and consent forms.", "Downloaded by every hub reader."],
    ["Compliance &rsaquo; Meetings", "Exco's Meetings, Agenda Points and Action Points.", "Exco, General Liaison, Advisory board. <b>Not</b> Super Admins."],
    ["Compliance &rsaquo; Action Points", "The organisation-wide tracker.", "Exco and General Liaison only."],
    ["Compliance &rsaquo; Incident log", "<i>Under construction.</i>", "—"],
], widths=["21%", "49%", "30%"])
COO.p("The hub is read by everyone holding a seat or Project Lead status, and never by plain volunteers. Its content is edited by the <b>COO, the CEO and the General Liaison</b> only: not the CFO or CGO, not the Advisory board, and not Branch Management.")

COO.h2("Your duties")
COO.proc("Approve an SOP or an Agreement draft", when="A submission card is on your Dashboard",
         steps=["Open the card. There is one card however many are waiting.",
                "Read the submission from the Operations Manager.",
                "<b>Approve</b> it (an SOP is published; an Agreement draft may now be signed), or <b>return it with a reason</b>. A returned one stands on its author until they act."],
         notes=["Approve Agreement drafts <b>before</b> signature. The signed copy is later filed against the approved draft without a second approval."])
COO.proc("Chase an Agreement past its renewal date", when="An Agreement shows red on your Dashboard",
         steps=["Contact the Operations Manager who renews it offline.", "When the renewed copy arrives, <b>file</b> it on the Agreements page. The red clears.",
                "If the arrangement has ended, mark the Agreement <b>ended</b>. It stays listed."],
         notes=["Mark an approved draft whose partner never signed as <b>abandoned</b>. Delete Agreements only to correct a mistake."])
COO.proc("Read branch reports", steps=["Open each new branch report from your Dashboard; it stays there until you do.", "Use the Branches page to spot a branch that has gone quiet. Nothing goes red, so look."])
COO.proc("Create a Save7 address for an approved volunteer",
         steps=["When a request from a personal address is to be approved, create the Save7 address from the Operations Hub before the approval is given.",
                "Give it to whoever is answering the request so the approval can name it."],
         notes=["Whether addresses cost anything or are limited in number is not yet settled."])
COO.ul(["<b>National Events.</b> Put them on from the Events page. As one of the three backstops (with the CEO and General Liaison) you may edit or cancel any Event.",
        "<b>Volunteers into Departments.</b> With Branch Managers and Operations Managers, steer volunteers with a specialised interest towards the matching Department."])

# =====================================================================  11 CFO
CFO = Chapter(
    "cfo", "11", "CFO",
    "The Finance Managers report to you, and the Finance Hub is yours: Save7's one ledger. All four Exco seats and the "
    "General Liaison write the books alike. What makes it yours is that the national duties are named to you.",
    card=[
        ("Owner of", "The <b>Finance Hub</b>. One set of books: a branch is a dimension on a line, never a book of its own."),
        ("Line", "Each branch's Finance Manager reports to you. Until a branch has one, their decisions are yours."),
        ("Named duties", "Claims approved and awaiting payment · Claims a Finance Manager cannot decide · Spend requests awaiting a decision · Section 18A certificates outstanding · a lapsed Budget period · budget plans of Projects with no home branch."),
        ("Who writes the books", "National Exco, the Advisory board while Advising, and the General Liaison. Super Admins and Observing members read."),
    ])
CFO.toc_note = "The Finance Hub map · Claims and payment · Spend requests · Budgets · 18A · co-signing"
CFO.h2("The Finance Hub, page by page")
CFO.table(["Page", "What it holds"], [
    ["Overview", "Cash on hand, income against spend, the action queue, and each branch's Budget burn."],
    ["Financial tracker", "The ledger itself, Budget against actual, and manual outgoing payments awaiting co-signatures."],
    ["Fuel claims · Branch spend", "Claims, their states and decisions."],
    ["Spend requests", "Requests pulled one way from the Google Form's sheet, with lead and decision states."],
    ["Claude seats", "Subscriptions Save7 pays for on people's own accounts, recovered from them unless Save7 funds the seat outright."],
    ["Section 18A", "Tax certificates issued to donors, and the donors themselves. Runs on the fixed March–February tax year."],
    ["Receipt vault · Asset register", "Receipts; and what Save7 owns, who holds it and when it was last verified."],
    ["Settings", "Organisation details, opening cash, the fuel rate, the financial year (starts in March today), the certificate issuer, Budgets by category and branch, bank accounts and co-signatories."],
    ["Your money (everyone)", "My claims · My branch spend · My Claude seat · My documents."],
], widths=["26%", "74%"])

CFO.h2("Procedures for whoever writes the books")
CFO.proc("Decide a Claim", who="Whoever writes the books; the duty names the CFO",
         steps=["Take Claims from branches with no Finance Manager, Finance Managers' own Claims, and Claims with no branch.",
                "Approve, reject or query, as in Procedure 6.1. Nobody decides their own Claim."])
CFO.proc("Pay a Claim", when="A fuel claim has been approved, or a Branch spend line was paid on someone's own card",
         steps=["Open Claims approved and awaiting payment.", "Make the payment, then mark it <b>paid</b>. A fuel claim's line posts to the ledger now.",
                "For Branch spend already posted on approval, mark it <b>paid out</b>. Nothing more posts."],
         notes=["Paying is open to whoever writes the books, including the claimant. The decision was the check."])
CFO.proc("Decide a Spend request", when="Its lead has approved it, and it is above the Finance Manager's threshold or the branch has none",
         steps=["Approve it (possibly for less), decline it with a reason, or query it.", "The money is then spent and logged as Branch spend lines naming the request. Overspend is flagged, not refused."])
CFO.proc("Set Budgets", steps=["In Settings, set an amount for a <b>branch</b> or a spend <b>category</b> for a period (the financial year by default). Two Budgets for the same target never overlap.",
                               "Replace a lapsed period. A Budget reports spend and never blocks it."],
         notes=["Budgets, category Budgets and Project budget plans are three views of the same money. Never add them together."])
CFO.proc("Record a Section 18A certificate", steps=["Open Section 18A, record the donor and issue the certificate.", "Clear outstanding certificates; they stand on you by name."])
CFO.proc("Co-sign a manual outgoing payment", who="Each co-signatory (a person, not a seat)",
         steps=["A manual payment awaiting signatures shows on the Financial tracker and on every co-signatory who has not signed.",
                "Sign it. Two signatures from two different people authorise it, and the duty clears at the second."],
         notes=["An unsigned payment still counts in the books and is flagged, not held back. Exco grant and withdraw co-signatory status."])
CFO.proc("Review a budget plan with no home", steps=["Review plans of Projects with no home branch, or homed at a branch with no Finance Manager, from your Dashboard.", "Accept, or return with a reason, as in Procedure 6.2."])
CFO.box("note", "Rules that keep the books honest", ["Nothing in the Finance Hub blocks spend: Budgets report, missing signatures flag.",
                                                    "A record a flow has posted is never deleted as a side effect of deleting something else.",
                                                    "Departments hold no Budget of their own. Their spend goes to the organisation under a category."])

# =====================================================================  12 CGO
CGO = Chapter(
    "cgo", "12", "CGO",
    "The Chief Growth Officer covers funders: Save7's relationships with the people and bodies who fund it, worked closely "
    "with the CFO on the money those relationships bring.",
    card=[
        ("Holds", "Everything in Chapter 8. No act the other Exco seats lack: covering funders is a responsibility, not a permission."),
        ("Works with", "The CFO on funding, and the General Liaison on funders' sign-ins."),
        ("Reads", "The Operations Hub's content, without editing it, like the CFO."),
        ("Writes", "The books, like every Exco seat."),
    ])
CGO.toc_note = "Funder relationships · sign-ins · what funders see"
CGO.proc("Bring a funder onto the platform",
         steps=[f"Open {path('Users', 'Funders')} (as an Exco seat you open the Users hub).",
                "Give the funder its <b>sign-in</b>. It is not a Save7 address, and the funder never appears in User approval.",
                "Keep the <b>internal note</b> on the funder current.",
                "Deactivate or reactivate the sign-in as the relationship changes."])
CGO.proc("Choose what funders see",
         steps=["Agree with Exco and the General Liaison which Projects to <b>publish to funders</b>. That is an organisational decision, never the Lead's.",
                "Publish them. Funders see those Projects with their milestones and figures, and nothing else: never Meetings or Agenda Points, and never another funder."])
CGO.box("note", "Donors and certificates", "A <b>donor</b> gives money and never holds a sign-in. Their Section 18A certificates are recorded in the Finance Hub (Chapter 11). Work with the CFO on these.")

# =====================================================================  13 ADVISORY BOARD
AB = Chapter(
    "advisory-board", "13", "Advisory board",
    "Retained Exco capability, held by people who have served on National Exco. Not an honorary title: you keep working "
    "access, in one of two states.",
    card=[
        ("Entry", "Only by a <b>Resolution</b> placing a retiring Exco member on the board. Never automatic."),
        ("Leaving", "By Resolution. Membership does not expire."),
        ("States", "<b>Advising</b> (the default): full edit, as Exco do day to day. <b>Observing</b>: read everything, change nothing."),
        ("Never", "The Users hub · the Action Point tracker · raising a Resolution."),
    ])
AB.toc_note = "Advising and Observing · what stays with the sitting Exco"
AB.table(["", "Advising", "Observing"], [
    ["Hubs, branches, Departments", "Full edit, everything a sitting Exco member does day to day", "Read everything"],
    ["Finance Hub", "Writes the books", "Reads"],
    ["Operations Hub content", "Reads (like the CFO and CGO)", "Reads"],
    ["Meetings archive", "Reads the record, not the room", "Reads"],
    ["Action Point tracker · Users hub", "No", "No"],
    ["Assigning seats, Super Admin, adding branches or Departments, deleting accounts", "No (settled 8 Dec 2026)", "No"],
    ["CEO's acts · moving Exco seats or board membership", "Never", "Never"],
], widths=["40%", "32%", "28%"])
AB.proc("Step down to Observing, or return", steps=["You may step yourself down to <b>Observing</b> at any time.", "Returning to <b>Advising</b> needs the CEO."],
        notes=["While Advising you may ice or thaw any Objective, and act as backstop where Exco do.", "Underneath the board you remain a volunteer with your original branch."])
AB.proc("Attend an Exco meeting", steps=["You hold no standing place in Exco's meeting. Any Exco member may invite you, and the General Liaison routes the invitation.",
                                         f"Read past meetings on {path('Operations Hub', 'Compliance', 'Meetings')}."])

# =====================================================================  14 SUPER ADMIN
SA = Chapter(
    "super-admin", "14", "Super Admin",
    "The only admin status there is: a flag on a person, not a seat. It lets you see everything and change nothing structural.",
    card=[
        ("Granted by", "National Exco, at their discretion. Exco hold it by default; the <b>Tech Department Head holds it by seat</b>."),
        ("Gives", "<b>Read</b> access to every hub across every branch and Department."),
        ("Except", "The <b>Meetings</b> page of Operations &rsaquo; Compliance, and the <b>Users</b> hub."),
        ("Edit rights", "None. What you may change still comes from your seat."),
    ])
SA.toc_note = "Read-everywhere access and its two carve-outs"
SA.ul([
    "Use it to <b>maintain the site and see the whole picture</b>. Typical holders are the General Liaison, the Tech Head, or a member who maintains the site.",
    "You read a Resolution's outcome but not its reason.",
    "You read every Branch Centre one branch at a time, as its own seat-holders do, plus the master volunteer tracker and Profiles.",
    "You never ice an Objective, decide anything, or keep accounts up to date: account upkeep is done in the Users hub, which you do not open.",
    "As a non-Exco holder you cannot grant or revoke Super Admin, assign seats, add branches or Departments, or override an Exco decision.",
])
SA.box("note", "Found a problem?", "Report bugs or missing features as a <b>Feature idea</b> on the Tech front page, so the decision is recorded and visible to everyone.")

# =====================================================================  15 FUNDER
FU = Chapter(
    "funder", "15", "Funder",
    "An organisation outside Save7, such as a corporate CSR partner or a key donor, given a read-only window onto Save7's work. "
    "This chapter is for the seats that manage funders.",
    card=[
        ("Is", "Not a member: no seat, no Dashboard, no access request. Signs in outside Save7 OS, never on the Sign-in page."),
        ("Managed by", "National Exco and the General Liaison, on the Users hub's Funders page. The CGO covers the relationship."),
        ("Sees", "Only Projects <b>published to funders</b>, with their milestones and figures. Never another funder."),
        ("Never sees", "Meetings, Agenda Points or anything not published."),
    ])
FU.toc_note = "What a funder is, sees and never sees"
FU.p("What a funder reads is reached from outside Save7 OS and is designed separately. Inside Save7 OS your work is limited to giving, noting, deactivating and reactivating sign-ins (Procedure 12.1) and choosing which Projects to publish (Procedure 12.2).")

ORDER = [EX, CEO, COO, CFO, CGO, AB, SA, FU]
