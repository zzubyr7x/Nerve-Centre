from lib import Chapter, path, chip

# =====================================================================  04 BRANCH MANAGER
BM = Chapter(
    "branch-manager", "4", "Branch Manager",
    "You run one branch: one university chapter. With the branch's Operations Manager and Finance Manager you form its "
    "Branch Management, which owns the branch's people from acceptance onwards.",
    card=[
        ("Appointed by", "National Exco. One per branch."),
        ("Works with", "The branch's Operations Manager and Finance Manager. Together you are <b>Branch Management</b>."),
        ("You open", f"{path('Branch Centre', 'Branch Managers')} and {path('Branch Operations Managers')} for your own branch · Operations Hub (read) · Finance Hub &rsaquo; Your money."),
        ("You edit", "Your own branch across hubs; you read other branches. Plus Objectives and Key Results for any unit, and standalone Action Points."),
        ("Yours alone", "Authoring your branch's volunteers' Project Lead MOUs (offline) · acting as lead on Spend requests that name no lead."),
        ("Dashboard carries", "Your branch's access requests (one row) · Action Points assigned to Branch Management."),
    ])
BM.toc_note = "Branch Management's joint duties · access requests · roster and dormancy · MOUs · branch Events"
BM.h2("Branch Management: what the three of you share")
BM.p("Everything in this section is held <b>jointly</b> by the Branch Manager, Operations Manager and Finance Manager of a branch. "
     "Each of you sees the same standing duty, and <b>any one of you acting clears it for all three</b>. No division of labour is needed; agree one offline if it helps.")
BM.table(["Joint duty", "Where you work it"], [
    ["Answer the branch's <b>access requests</b>", f"Your Dashboard row, or {path('Branch Managers', 'Volunteers')}"],
    ["Own volunteers through <b>dormancy review, deactivation and reactivation</b>", "The roster on the Volunteers page, or the master tracker in the Operations Hub"],
    ["Put the branch's <b>Events</b> on, with no approval", f"{path('Branch Managers', 'Events')}"],
    ["Write <b>Objectives and Key Results</b> for any unit, each of you alone", "OKRs Hub"],
    ["Act on <b>Action Points</b> assigned to Branch Management", "Each of you gets it and accepts it separately"],
], widths=["55%", "45%"])
BM.box("watch", "Money is not joint", "The branch's Claims, Project budget plans and smaller Spend requests are the <b>Finance Manager's alone</b>, or the CFO's while the branch has none. Branch Manager and Operations Manager see the branch's Claims by name under Your money, and write nothing in the books.")

BM.proc("Answer an access request", who="Any of the branch's Branch Management",
        when="<i>Access requests awaiting an answer</i> is in your Workflow",
        steps=[
            f"Open the row on your Dashboard, or {path('Branch Centre', 'Branch Managers', 'Volunteers')}. Pending requests are listed first.",
            "You see the person's name, address, the branch they chose and when they asked. You see <b>nothing of the course</b>: every request has already passed it.",
            "If they asked from a <b>personal</b> address, the approval must name the <b>Save7 address</b> their account will live on. Arrange it first: the COO is in charge of creating Save7 addresses, and any member of National Exco may create one, from the Operations Hub.",
            "<b>Approve</b>, or <b>reject</b> with a reason if you want one. The person sees the reason and may ask again.",
            "Tell the person offline. <b>Nothing emails them</b>; they find out by signing in again.",
        ],
        result="An approved person shows on the Approved list as <i>Approved, not signed in yet</i> until their first sign-in claims the account.",
        notes=["Requests never lapse. Answer them rather than letting them sit.", "National Exco and the General Liaison can also answer any request from the Users hub."])
BM.proc("Read the roster and do a dormancy review", who="Any of the branch's Branch Management", when="When you choose; nothing schedules it",
        steps=[
            f"Open {path('Branch Managers', 'Volunteers')}. The roster is the Operations Hub's master volunteer tracker filtered to your branch.",
            "Filter by <b>Activity</b>: <i>Recent</i> (≤30 days since last seen), <i>Quiet</i> (31–120) or <i>Dormant</i> (over 120). Open a row to see the person's <b>Profile</b>.",
            "For each dormant volunteer, choose: <b>reach out offline</b>, <b>deactivate</b> the account, or <b>leave it be</b>.",
            "To bring someone back, flip the switch to <b>reactivate</b>. Their Department memberships return with them.",
        ],
        notes=["The Activity band is information only. It never deactivates anyone and never puts a duty on you.",
               "Graduating is never a reason to deactivate. <b>Deleting</b> an account is Exco's last resort, not yours.",
               "Moving a volunteer to another branch is done by National Exco or the General Liaison."])
BM.proc("Put on a branch Event", who="Any of the branch's Branch Management",
        steps=[f"Open {path('Branch Managers', 'Events')}.",
               "Add the title, date (and end date), times, place and an optional cap.",
               "Choose who may sign up: <b>the branch's volunteers</b> (the default) or <b>anyone</b>.",
               "Name an organiser. It defaults to you; anyone else you name must accept.",
               "Save. No approval is needed. Ask Media through a Content Request if you want coverage."])

BM.h2("The Branch Manager's own work")
BM.proc("Author a volunteer's Project Lead MOU", when="A volunteer from your branch has an idea for a Project",
        steps=[
            "Work the MOU up with the volunteer <b>offline</b>: responsibilities, expectations, deliverables, KPIs and targets. Use the MOU template in Operations Hub &rsaquo; Compliance &rsaquo; Templates.",
            "Hand it to the <b>General Liaison</b>, who routes it to National Exco for sign-off.",
            "Once Exco sign it off, the General Liaison enters the record. The volunteer becomes a Project Lead from that moment.",
            f"Follow it on {path('Branch Managers', 'MOUs')}. This read-only list shows your branch's records: who holds one, whether it is used, and the Project it became.",
        ],
        notes=["This is the Branch Manager's alone. Neither the Operations Manager nor the Finance Manager drafts one.",
               "Authoring it is your whole part. You don't grant or revoke the status, and you hold no write over the resulting Project. The branch owns the person; the Lead owns the work."])
BM.proc("Act as lead on a Spend request", when="A Spend request for your branch names no lead on the platform",
        steps=["Review the request from the Google Form, which Save7 OS pulls into the Finance Hub's Spend requests page.",
               "Approve it or decline it as its lead. Only then does it go to Finance for a decision.",
               "Tell the requester the outcome. They hear it from their lead, not from the platform."])
BM.proc("Read the branch at a glance",
        steps=[f"Open {path('Branch Managers', '[Branch] at a glance')} to see the branch's Projects, its Objectives and its latest branch report.",
               "It is read from the hubs that hold them, and nothing on it is edited here. To read across branches, use the Operations Hub's Volunteers and Branches pages."])
BM.box("note", "Point volunteers at Departments", "With the Operations Manager and the COO, you steer volunteers with a specialised interest towards the matching Department. "
       "That is advice: send them to the Departments Hub to ask. Joining is between them and the Head.")
BM.box("cannot", "What stays outside the Branch Manager", [
    "Writing anything on a Project homed at your branch. That is its Lead's.",
    "Granting Project Lead status, which comes only from the MOU record.",
    "Deciding Claims or budget plans. That is the Finance Manager's (or the CFO's).",
    "Deleting accounts, assigning seats or moving volunteers between branches.",
    "Opening the Users hub.",
])
BM.routine(["Clear the branch's access requests.", "Run a dormancy review now and then.", "Follow the MOUs page for drafts in progress.",
            "Keep the branch's Events listed.", "Write or update the branch's Objectives.", "Read the latest branch report."])

# =====================================================================  05 OPERATIONS MANAGER
OM = Chapter(
    "operations-manager", "5", "Operations Manager",
    "You run one branch's operations team and report straight to the COO. You draft the branch's SOPs and Agreements, "
    "brief its volunteers, and write its branch reports.",
    card=[
        ("Appointed by", "National Exco. One per branch."),
        ("Reports to", "The <b>COO</b>, while working alongside your Branch Manager."),
        ("You open", f"{path('Branch Centre', 'Branch Operations Managers')} (your submissions and branch reports) · {path('Branch Managers')} for your branch · Operations Hub (read)."),
        ("You oversee", "All of the branch's volunteers, all its Project Leads as people, and new-volunteer onboarding."),
        ("You also hold", "Branch Management's joint duties (Chapter 4) and OKR authorship for any unit."),
        ("Dashboard carries", "Your branch's access requests · any SOP or Agreement draft of yours returned with a reason."),
    ])
OM.toc_note = "Onboarding · SOPs · Agreements and renewals · branch reports"
OM.h2("Look after the branch's people")
OM.proc("Onboard and brief new volunteers",
        steps=["Answer access requests with the rest of Branch Management (Procedure 4.1). You can answer from your Dashboard.",
               "Use the master tracker's <b>onboarding</b> filter (Operations Hub &rsaquo; Volunteers, or your branch's roster) to see how far each new volunteer has got.",
               "<b>Brief volunteers from the SOPs.</b> Plain volunteers cannot open SOPs, so talk them through what they need rather than handing the document over.",
               "Point volunteers with a specialised interest at the matching Department."],
        notes=["Overseeing a Project Lead means looking after them as a person. It gives you no write on their Project."])

OM.h2("SOPs: write down how Save7 does things")
OM.flow([("Draft offline", "use the SOP template"), ("Submit", "from your hub"), ("Waits on the COO", "one card; never lapses"),
         ("Approved", "published in the Operations Hub"), ("or Returned", "with a reason, back to you")])
OM.proc("Submit an SOP for approval", when="A recurring activity needs a written way of doing it (a campus stall, a hospital visit)",
        steps=[
            "Download the <b>SOP template</b> from Operations Hub &rsaquo; Compliance &rsaquo; Templates and draft offline.",
            f"Submit it from {path('Branch Operations Managers')}. It stays listed under your <b>submissions</b> until it is approved, withdrawn or resubmitted.",
            "It waits on the COO's Dashboard. The CEO or the General Liaison may also approve it.",
            "If it is <b>returned with a reason</b>, it stands on your Dashboard until you resubmit or withdraw it.",
        ],
        result="Once approved it is published in the Operations Hub's SOPs, readable by everyone holding a seat or Project Lead status.")

OM.h2("Agreements with outside organisations")
OM.p("An <b>Agreement</b> is signed between Save7 and an outside organisation: a hospital, a university or another NGO. That holds even when the paper calls itself a memorandum of understanding. "
     "It is not an MOU, which is internal. Agreements are drafted and negotiated offline. Their signed copies are kept on the Compliance section's Agreements page, read by everyone who reads the Operations Hub.")
OM.proc("Submit an Agreement draft", when="Before anyone signs it",
        steps=[
            "Negotiate the draft offline with the partner.",
            f"Submit the draft from {path('Branch Operations Managers')}, naming the <b>partner organisation</b>, the <b>branch</b> it serves, and a <b>renewal date</b> if it has one.",
            "Wait for the <b>COO's approval before it is signed</b>. Approval after a signature could undo nothing.",
            "If it is returned with a reason, revise and resubmit, or withdraw it. A returned draft stands on your Dashboard until you do.",
            "Once approved and signed by the partner, give the signed copy to the COO (or another hub editor) to file against the approved draft. No second approval is needed.",
        ],
        notes=["An approved draft waiting for the partner's signature shows as <i>Not yet signed</i> on the Agreements page. It is on nobody's Dashboard, because the signature is the partner's to give."])
OM.proc("Renew an Agreement",
        steps=["Watch the renewal date of your branch's Agreements on the Agreements page.",
               "Do the renewal offline with the partner before the date.",
               "Hand the renewed signed copy to the COO to file. You cannot file it yourself; until it is filed, the Agreement is red on the COO's Dashboard."])

OM.h2("Branch reports")
OM.proc("Write a branch report", when="Whenever there is something to account for; it owes no date",
        steps=[f"Open {path('Branch Operations Managers')} and add a branch report: a title, the date and the account. It is an Update, so it can be edited but never deleted.",
               "It shows on the Operations Hub's <b>Branches</b> page with its date, and waits on the <b>COO's and CEO's</b> Dashboards until each has opened it."],
        notes=["This is the operations line's account to the COO. Nothing goes red if it is late, but the Branches page shows how long ago the branch last reported, so a quiet branch is visible."])
OM.box("cannot", "What stays outside the Operations Manager", [
    "Drafting a Project Lead MOU. That is the Branch Manager's alone.",
    "Editing the Operations Hub's content. You reach it by submission.",
    "Filing a signed or renewed Agreement.",
    "Deciding money. That is the Finance Manager's.",
])
OM.routine(["Answer the branch's access requests.", "Check for returned SOPs and Agreement drafts.", "Write a branch report when there is news.",
            "Watch your Agreements' renewal dates.", "Brief new volunteers from the current SOPs.", "Use the onboarding filter on the roster."])

# =====================================================================  06 FINANCE MANAGER
FM = Chapter(
    "finance-manager", "6", "Finance Manager",
    "You are the one branch seat that decides money, and only for your own branch. You work from the Finance Hub and your Dashboard. "
    "There is no Finance Managers hub.",
    card=[
        ("Appointed by", "National Exco. One per branch. Until a branch has one, all of this is the CFO's."),
        ("Reports to", "The <b>CFO</b>. No national Finance Department sits in between."),
        ("You open", "Finance Hub &rsaquo; Your money (your branch's Claims by name) · Branch Centre's two hubs for your branch · Operations Hub (read)."),
        ("You decide", "Your branch's Claims · budget plans of Projects homed at your branch · your branch's Spend requests below the threshold."),
        ("You also hold", "Branch Management's joint duties (Chapter 4), done from your Dashboard and the master tracker."),
        ("Dashboard carries", "Claims to decide · budget plans to review · Spend requests awaiting your decision · access requests."),
    ])
FM.toc_note = "Deciding Claims · reviewing budget plans · Spend requests below the threshold"
FM.proc("Decide a branch Claim", when="A fuel claim or Branch spend line from your branch is pending",
        steps=["Open it from your Dashboard or the Finance Hub (Fuel claims, or Branch spend).",
               "Check it: distance at the frozen fuel rate, or the amount against its receipt, and the Project and Spend request it names.",
               "Choose <b>approve</b>, <b>reject</b> or <b>query</b>. A query goes back to the claimant to answer before you decide.",
               "Approving a <b>Branch spend</b> line posts it to the ledger immediately. Approving a <b>fuel claim</b> leaves it awaiting payment by whoever writes the books."],
        notes=["You never decide <b>your own</b> Claim. That goes to the CFO, as do Claims with no branch.",
               "A Branch spend line that names no Spend request is <b>flagged, not refused</b>. Nothing caps a Claim; the branch's Budget reports the total."])
FM.proc("Review a Project's budget plan", when="A Project homed at your branch submits its plan",
        steps=["Open the plan from your Dashboard. It opens in the Projects Hub.",
               "Read it line by line against the Project's MOU and purpose.",
               "<b>Accept</b> it, or <b>return it with a reason</b>. It never lapses, so don't leave it waiting.",
               "An accepted plan becomes the Project's budget, shown against its spend."])
FM.proc("Decide a Spend request below the threshold",
        steps=["Open it from your Dashboard or Finance Hub &rsaquo; Spend requests. It reaches you only after its lead has approved it.",
               "Approve it (you may approve less than was asked), decline it with a reason, or query it.",
               "Anything <b>above the threshold</b> goes to the CFO. The threshold is set when the first Finance Manager is appointed."],
        notes=["The requester hears the outcome from their lead. Later spend over the approved amount is flagged, not refused."])
FM.box("note", "Budgets", "Your branch's <b>Budget</b> for the period is set by whoever writes the books in the Finance Hub's settings. You and Branch Management read it. It reports spend against the allotment and never blocks a Claim.")
FM.box("cannot", "What stays outside the Finance Manager", [
    "Marking a Claim <b>paid</b>. The money leaves the organisation's account, and no branch holds one.",
    "Posting anything to the ledger by hand, or keeping a second set of books for the branch.",
    "Deciding your own Claim, another branch's, or one with no branch.",
    "Spend requests above the threshold. Those are the CFO's.",
])
FM.routine(["Clear pending Claims from your branch.", "Review submitted budget plans.", "Decide Spend requests below the threshold.",
            "Answer queries you raised once the claimant replies.", "Read your branch's Budget burn.", "Help clear the branch's access requests."])

# =====================================================================  07 GENERAL LIAISON
GL = Chapter(
    "general-liaison", "7", "General Liaison",
    "The single org-wide seat between National Exco and everyone reporting to it. You route, you keep the records, "
    "you help write the books, and you open the Users hub alongside Exco.",
    card=[
        ("Appointed by", "National Exco. One holder; not an Exco seat."),
        ("Reach", "Full access to every hub across every branch and Department, the same as National Exco, including the Users hub."),
        ("You keep", "The Meetings record and Action Point tracker · MOU records · branchless volunteers' lifecycle · the books, beside Exco."),
        ("You edit", "The Operations Hub's own content, with the COO and the CEO."),
        ("You route", "Project Lead MOUs to Exco · Department reports · requests to discuss something with Exco, including meeting invites."),
        ("Dashboard carries", "Department reports not yet opened · branchless access requests · MOUs waiting for a Project to be created."),
    ])
GL.toc_note = "Routing · MOU records · Meetings and Action Points · Users hub · branchless volunteers · the books"
GL.h2("Routing and records")
GL.proc("Route a Project Lead MOU to Exco",
        steps=["Receive the MOU from its author (Branch Manager, Department Head, or yourself working with a branchless volunteer).",
               "Put it to National Exco for sign-off. The review and the signing happen offline.",
               "Once signed off, enter the record (next procedure)."])
GL.proc("Enter an MOU record", when="The moment Exco sign an MOU off",
        steps=[
            f"Open {path('Operations Hub', 'Compliance', 'MOUs')}.",
            "Enter the record: its <b>holder</b> and the date Exco signed it off. Upload the <b>signed copy</b>; it is required, because a record with no document asserts a sign-off nobody can check.",
            "Enter a Project Lead MOU either <b>unattached</b> (a new Project may be created from it) or <b>against an existing Project</b> (making its holder that Project's successor Lead).",
            "The platform issues the <b>code</b> (for example #MOU-0042). It is never typed or reused.",
            "For a <b>Department Head MOU</b>, enter the same shape of record, naming the Department. It confers nothing; the seat itself is assigned in the Users hub.",
        ],
        result="The holder becomes a Project Lead immediately, and the unused MOU waits on their Dashboard until they create the Project.",
        notes=["If the idea is dropped before a Project exists, <b>withdraw</b> the record to take it off the holder's Dashboard.",
               "Everyone who reads the Operations Hub sees the MOUs list. Only those a record names open its signed copy."])
GL.proc("Handle Department reports", when="A new Department report is on your Dashboard",
        steps=["Open it. It stays on your Dashboard until you do.",
               "Carry anything worth raising into Exco's meeting as an <b>Agenda Point</b>."])

GL.h2("Exco's meetings and Action Points")
GL.proc("Log a Meeting", when="After each weekly Exco meeting (Exco can do this as backstop)",
        steps=[f"Open {path('Operations Hub', 'Compliance', 'Meetings')} and create the Meeting: a title, the date and <b>attendance</b>, including any guests.",
               "Add an <b>Agenda Point</b> for each item: a heading and a note of what was discussed or decided.",
               "Raise <b>Action Points</b> off Agenda Points: owners (people, or a branch's Branch Management), a due date and a note. Choose, for each one, whether owners outside Exco may see the Agenda Point behind it.",
               "Link any <b>Resolution</b> taken under an Agenda Point."],
        notes=["Being named as a guest gives no access to the minutes or the record.",
               "Corrections are made in place and stamped <i>edited</i> with who and when; earlier versions stay readable. There is no confirming of minutes.",
               "A Meeting is deleted only to correct a mistake, and not while any Action Point still hangs off it."])
GL.proc("Work the Action Point tracker",
        steps=[f"Open {path('Operations Hub', 'Compliance', 'Action Points')}. Only you and National Exco see it.",
               "Filter by person to see outstanding and overdue items, and who has not accepted a standalone one.",
               "As backstop you may tick an item done, change its date or owners, or cancel it with a reason. Delete only to correct a mistake."])

GL.h2("Access: the Users hub")
GL.p("You open the <b>Users</b> hub with National Exco and nobody else. It has <b>User approval</b> (tabs: Pending, Approved, Rejected, Deleted, with a search across all four) and the <b>Funders</b> page.")
GL.proc("Invite someone in without the course",
        steps=["Arrange a Save7 email address for them first.",
               "In Users &rsaquo; User approval, send the invitation to that address. Sending it <b>is</b> the approval.",
               "It shows on Approved as <i>Invited, not signed in yet</i> with your name, until their first sign-in claims it. You may <b>withdraw</b> it until then; this leaves no record.",
               "They arrive branchless and in your care until someone flips the <b>branch</b> switch, unless they were already Pending with a branch named."],
        notes=["The form refuses an address that is already approved. An address with a Pending request is simply approved by the invitation."])
GL.proc("Answer access requests",
        steps=["Answer every <b>branchless</b> request (one row on your Dashboard).",
               "You may answer any request in the country from the Pending tab, but a branch's own requests are normally its Branch Management's.",
               "Reject with a reason if needed. The person sees it and may ask again."])
GL.proc("Move a volunteer between branches, or deactivate a branchless one",
        steps=["Find the person on the Approved tab, or on the master volunteer tracker.",
               "Flip the <b>branch</b> switch to move someone who has changed university. This is yours and Exco's.",
               "For <b>branchless</b> volunteers you own the whole lifecycle: dormancy review, <b>deactivate</b> and <b>reactivate</b>, with Exco as backstop."])
GL.proc("Manage a Funder's sign-in",
        steps=["Open Users &rsaquo; Funders.", "Give the funder its sign-in, keep an internal note on it, or deactivate and reactivate it.",
               "With Exco, choose which Projects are <b>published to funders</b>. A Project's Lead never does this."])

GL.h2("More of the seat")
GL.ul([
    "<b>The books.</b> You write the Finance Hub beside National Exco: post to the ledger, decide and pay Claims, record Section 18A certificates and keep the hub's settings (Chapter 11). You never decide your own Claim.",
    "<b>Operations Hub content.</b> You edit it with the COO and the CEO: SOPs (you may approve one), Templates, filing signed Agreements, the nation's Events (you are one of the three Event backstops).",
    "<b>Resolutions.</b> You may raise one and put it to the CEO. Anyone outside Exco who wants one raised asks you.",
    "<b>OKRs.</b> You may write Objectives and Key Results for any unit, but not the Mission &amp; vision, Strategy or Pillars.",
    "<b>Advisory board invites.</b> When an Exco member invites an Advisory board member to a meeting, you route the invitation.",
])
GL.box("cannot", "What stays outside the General Liaison", [
    "Authoring or signing off MOUs other than your own.",
    "Assigning seats, granting Super Admin, adding branches or Departments, or deleting accounts.",
    "Writing the Mission &amp; vision, Strategy or Pillars.",
    "Approving a Resolution. That is the CEO's.",
])
GL.routine(["Open new Department reports.", "Answer branchless access requests.", "Enter MOU records the day they are signed off.",
            "Log the week's Meeting and its Action Points.", "Scan the Action Point tracker for red.", "Check waiting Claims and payments in the books."])

ORDER = [BM, OM, FM, GL]
