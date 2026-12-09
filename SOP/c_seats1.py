from lib import Chapter, path, chip

# =====================================================================  01 VOLUNTEER
V = Chapter(
    "volunteer", "1", "Volunteer",
    "The base layer every account holds. Whatever seat you hold later, you are a volunteer underneath it, "
    "and everything in this chapter stays true for you.",
    card=[
        ("Held by", "Every account. Seats and statuses are added on top of it."),
        ("You get in by", "Doing the course and being approved, or being invited (Part 1)."),
        ("Looked after by", "Your branch's Branch Management, or the General Liaison if you have no branch."),
        ("You open", "Dashboard · OKRs Hub · National Centre (Projects Hub, Departments Hub, every Department's front page) · Finance Hub &rsaquo; Your money."),
        ("You write", "Five things only: a Key Result you own, content in a Department you joined, the Board of a Project Team you sit on, your own Claims, and an Event you organise."),
        ("Not in your nav", "Operations Hub, Branch Centre and Users. Project Lead status opens the Operations Hub to read."),
    ])
V.toc_note = "Key Results · joining Departments and Projects · the Board · Claims · Events · requests"
V.box("rule", "Your five writes", "<ol style='margin:0;padding-left:4.6mm'>"
      "<li><b>Owning a Key Result</b>: its progress, your acceptance, its health, its done tick, its Updates and its supporting units.</li>"
      "<li><b>Content in a Department you have joined</b>: never its membership, permissions or another Department's hub.</li>"
      "<li><b>The Board of a Project Team you sit on</b>: your own Tasks, moving cards, ticking your Tasks done.</li>"
      "<li><b>Lodging your own Claims</b>, and withdrawing one while it is still pending.</li>"
      "<li><b>An Event you have accepted to organise</b>: editing it, cancelling it and removing sign-ups.</li></ol>"
      "Everywhere else, the ability to change something comes from a seat.")

V.h2("Start every session on your Dashboard")
V.p("For many volunteers the Key Results they own are the only thing in <i>Workflow</i>, and that is normal. "
    "Your Dashboard also shows what you are waiting on, the Events you signed up to and the Projects you belong to (Part 1 lists the seven sections).")
V.proc("Read and clear your Workflow", when="Every time you sign in",
       steps=[
           "Open your Dashboard (you land on it automatically).",
           "Work down <i>Workflow</i> from the top. Red items have passed their date; the oldest is first.",
           "Open an item to act on it. Tick an <b>Action Point</b> or a finished <b>Key Result</b> done straight from its row.",
           "Answer any <b>invitation</b> waiting on you: to join a Project, to join a Department, or to organise an Event. Accept or decline it.",
           "Glance at <i>Waiting on others</i> to see where your Claims, join requests, Content Requests and Feature ideas stand.",
       ],
       result="Nothing in Workflow is red without a reason you know about.")

V.h2("The OKRs Hub: take on and report work")
V.p("Every member reads the whole ladder. You may <b>add yourself as an owner of any Key Result</b>, owned or unowned, in any unit. "
    "Nobody approves it and the existing owners have no say. Taking it is the act.")
V.proc("Take on a Key Result", who="Any member",
       steps=[
           f"Open {path('OKRs Hub')} and use the <b>Unowned</b> filter to find work nobody is doing yet. You can also filter by unit, Pillar, Objective or supporting unit.",
           "Open the Key Result and read its Objective, its target date and its latest Updates.",
           "Add yourself as an owner. Adding yourself counts as your acceptance.",
           "It now appears in your Dashboard's <i>Workflow</i>. If it has a target date, it will go red there once that date passes.",
       ],
       result="You are an owner. You may later remove yourself, but only because you added yourself. A Key Result someone else gave you goes back through whoever gave it.")
V.proc("Accept a Key Result you were given", when="Someone holding a seat or Project Lead status has attached you as an owner",
       steps=["Open it from <i>Workflow</i>.", "Accept it. There is no decline button: not accepting is the visible refusal, and the creator sees it.",
              "If you cannot take it on, say so to the person who raised it. Only they (or another seat-holder) can remove you."])
V.proc("Report progress on a Key Result", who="An owner", when="Whenever something moves; nothing chases you",
       steps=[
           "Slide <b>progress</b> (0–100). It is your claim, and nothing computes it.",
           "Set <b>health</b>: <i>On track</i>, <i>At risk</i>, <i>Off track</i> or <i>Paused</i>. Health is shared between owners, and the last change stands.",
           "Moving to <i>At risk</i>, <i>Off track</i> or <i>Paused</i> <b>must be saved together with an Update saying why</b>. Moving back to <i>On track</i> needs none.",
           "Write an <b>Update</b>: a title (even just <i>General check-in</i>), the date and what happened. It records the progress and health as they stood when you wrote it.",
           "If you need help from another part of the organisation, add it under <b>supporting units</b> (a Department, a branch, a branch's Branch Management, or National Exco). It obliges them to nothing; it just records who you are relying on.",
           "When the work is finished, tick <b>done</b>. Progress goes to 100 and it leaves your Dashboard while staying on the ladder.",
       ],
       notes=["There is no <i>Missed</i> and no <i>Blocked</i>. If the work is stuck because of another unit, set <i>At risk</i>, name that unit in supporting units and write a dated Update.",
              "<i>Paused</i> stops the target-date clock. A missed Key Result stays red until someone holding a seat rewords, redates or deletes it.",
              "If its Objective is put <b>on ice</b>, the Key Result is frozen with it and leaves your Dashboard until it is thawed."])

V.h2("Departments: join one and work in its hub")
V.p("Save7's four Departments are <b>Media</b>, <b>Tech</b>, <b>Research</b> and <b>Education</b>. Every member can read each Department's "
    "<b>front page</b>. What lies behind it is for its members. You may belong to several Departments at once.")
V.proc("Ask to join a Department", who="Any member",
       steps=[
           f"Open {path('National Centre', 'Departments Hub')}. The directory gives each Department's Head, what it is for, what it is working on and your own standing in it.",
           "Open the Department's front page and ask to join. Your request shows as pending on that page and in <i>Waiting on others</i>.",
           "Wait for the Head or a co-head to answer. Requests never lapse. You may withdraw yours at any time.",
           "If you are declined (a reason is optional), you may ask again.",
           "If a Head <b>invites</b> you instead, the invitation waits in your <i>Workflow</i>. You must accept it to become a member.",
       ],
       result="You are a member. You can now enter the hub behind the front page and write its content.",
       notes=["A Department with <b>no Head and no co-head</b> is closed to requests until one is appointed.",
              "Your Branch Management has no say in this. The branch looks after you as a person; the Head owns the work.",
              "You may <b>leave</b> at any time. A Head may remove you, and you may ask again afterwards.",
              "If the Head marks you <b>inactive</b> in that Department, you can still enter and read the hub but cannot write until the Head clears the flag. It does not affect your account or your branch."])
V.proc("Ask Media to make something (Content Request)", who="Any member",
       steps=[
           f"Open {path('Departments Hub', 'Media')} and go to the Content section on its front page.",
           "Fill in a tagline, a description, the <b>date wanted</b>, the type (post, reel, long-form) and the <b>channels</b> (website, Facebook, YouTube, Instagram, TikTok, LinkedIn…).",
           "Submit it. Follow it from <i>Waiting on others</i> on your Dashboard, because you cannot open Media's working pages.",
       ],
       result="A Media member accepts it and sets a scheduled publish date, or declines it with a reason. A declined request stays on your Dashboard with its reason until you dismiss it. An accepted one clears when it is published.")
V.proc("Suggest a change to Save7 OS (Feature idea)", who="Any member",
       steps=[f"Open {path('Departments Hub', 'Tech')}. Its front page is live even though Tech is under construction.",
              "Check the list first. Every member sees every idea with its state and the decision note, so you won't file a duplicate or re-ask something already declined.",
              "File a title and, if you like, what you mean by it. It sits in <i>Waiting on others</i> until decided, and you may withdraw it while it is pending."],
       result="The Tech Head (or National Exco while Tech has no Head) approves or declines it. A decline always carries a reason.")

V.h2("Projects: join a team and work the Board")
V.p("Every Project is visible to every member. Its <b>eligibility</b> decides who may join, not who may look. Its <b>Board</b> of Tasks is read only by its team, its Lead and the seats that read everything.")
V.proc("Join a Project", who="Any eligible member",
       steps=[
           f"Open {path('National Centre', 'Projects Hub')}. Search by name, filter by home branch or status, and switch on <b>Open to me</b>. Active and Inactive Projects show by default; ask for On ice, Completed or Cancelled ones if you want them.",
           "Open the Project's page to read its overview, Lead, status, eligibility (as it applies to you), the ladder it serves, its Updates, team and Events.",
           "Ask to join. The request shows on the page and in <i>Waiting on others</i>. Withdraw it if you change your mind.",
           "The Lead or a co-lead approves or declines (a reason is optional). If declined, you may ask again.",
           "If you are <b>invited</b>, accept or decline the invitation in your <i>Workflow</i>.",
       ],
       result="You are on the Project Team. It appears under <i>My Projects</i> on your Dashboard with your role, if the Lead gave you one.")
V.proc("Work the Project Board", who="A Project Team member",
       steps=[
           "Open the Board from the Project's page or from <i>My Projects</i>.",
           "Add your <b>own Tasks</b>. A Task with a due date appears on your Dashboard; an undated Task is a note to yourself.",
           "Take an <b>unowned</b> Task by adding yourself. No approval is needed, and you may drop a Task you took yourself.",
           "Move cards between columns as work moves. Flag a card <b>blocked</b> with a note if it is stuck. The flag never names another unit.",
           "Tick your own Tasks done. Tasks the Lead assigns to you need no acceptance: joining the team was the agreement.",
       ],
       notes=["You do not write the Project's Updates, overview or tracker. Those belong to the Lead and co-leads.",
              "You may <b>leave</b> a team at any time, and the Lead may remove you. If the Project's eligibility is narrowed later, nobody already on the team is removed.",
              "When a Project is Completed or Cancelled, its Board becomes read-only and your open Tasks leave your Dashboard."])

V.h2("Your money: Claims and reimbursements")
V.p(f"Everyone reaches {path('Finance Hub', 'Your money')}: <b>My claims</b>, <b>My branch spend</b>, <b>My Claude seat</b> and <b>My documents</b>. "
    "Nobody without a seat needs the books, so that is all a volunteer sees.")
V.flow([("Spend request", "BEFORE spending, on the Google Form"), ("Spend it", "keep the receipt"), ("Lodge a Claim", "fuel or Branch spend; pending"),
        ("Decided", "approved, rejected or queried"), ("Paid", "Save7 pays you back")],
       caption="A Spend request asks permission before money is spent. A Claim asks to be paid back or have spend accepted afterwards.")
V.proc("Lodge a Claim", who="The person who drove or paid",
       steps=[
           f"Open {path('Finance Hub', 'Your money', 'My claims')} (fuel) or {path('My branch spend')} (a purchase for your branch).",
           "For a <b>fuel claim</b>, enter the distance driven. The fuel rate in force is frozen onto your claim, so a later rate change never alters it. Attach odometer evidence if asked.",
           "For a <b>Branch spend</b> line, enter the amount and attach the <b>receipt</b>. Name the Project it was for and the Spend request it carries out, if there was one.",
           "Lodge it. It shows as <i>pending</i> in <i>Waiting on others</i>. You may withdraw it while it is pending.",
           "If it is <b>queried</b>, answer the query. The decision waits for you.",
       ],
       result="Your branch's Finance Manager (or the CFO where there is none, or for claims with no branch) decides it. Fuel claims are then paid. A Branch spend line counts as spent once approved, and if you paid with your own money you are <b>paid out</b> later.",
       notes=["Nobody decides their own Claim, whatever seat they hold.", "Once a Claim is decided, changing it is a finance correction. Ask whoever writes the books."])
V.box("watch", "Spending before you have approval", "If you need to spend money first, ask on the <b>Spend request Google Form</b>. It is the only way in, and you do not need the platform for it. "
      "Your lead (the person on the platform the form names, else your Branch Manager, else the General Liaison) approves it first, then Finance decides. "
      "You will hear the outcome from your lead. Spending more than was approved is flagged, not refused, but it still has to be explained.")

V.h2("Events: sign up, or organise one")
V.proc("Sign up to an Event", who="Any member the Event is open to",
       steps=["Find Events in your Dashboard's <i>Open work</i> or on your units' own pages: your branch, your Projects, your Departments.",
              "Open the Event's page to see its details, organiser and who has signed up.",
              "Sign up. If you cannot go, withdraw: that frees a place on a capped Event.",
              "If you are not allowed to sign up, the page tells you who the organiser is. Ask them."],
       result="It appears in <i>Your events</i> until its date passes. If it is moved you see the new date; if it is cancelled it shows at the top with the reason.")
V.proc("Organise an Event you were asked to run", when="An invitation to organise is in your Workflow",
       steps=["Accept the invitation. It never lapses, and declining is also an answer.",
              "Edit the Event as needed: details, cap, and who may sign up (<b>its own people</b> or <b>anyone</b>).",
              "Remove people signed up if you must. Narrowing who may sign up or lowering the cap removes nobody who is already signed up.",
              "Cancel it with a reason if it cannot go ahead. Do not delete it: deleting is only for mistakes."],
       notes=["Nothing is recorded after the day: no attendance and no no-shows."])

V.h2("Your record and your account")
V.ul([
    "<b>Last seen</b> is the last time you opened Save7 OS. From it, the platform shows an <b>Activity</b> band to the people who look after volunteers: <i>Recent</i> (up to 30 days), <i>Quiet</i> (31–120 days) or <i>Dormant</i> (over 120). It is information only and switches nothing off.",
    "<b>Changing university?</b> Tell your Branch Management. Moving you between branches is done by National Exco or the General Liaison.",
    "<b>Graduating</b> does not end your volunteering or your account.",
    "<b>Deactivated</b> accounts can do nothing, but your Department memberships survive and return when you are reactivated.",
])
V.box("cannot", "What a volunteer does not do", [
    "Write Objectives or Key Results, or raise Action Points. That needs a seat or Project Lead status.",
    "Write a Project's Updates, overview or tracker, or answer its join requests.",
    "See the Operations Hub, Branch Centre or the books.",
    "Decide anyone's Claim, including your own.",
])
V.routine(["Open your Dashboard and clear red items first.", "Write an Update on each Key Result you own when it moves.",
           "Answer invitations rather than leaving them.", "Check <i>Waiting on others</i> for queried Claims.",
           "Look at <i>Open work</i> when you have capacity.", "Withdraw from Events you can no longer attend."])

# =====================================================================  02 PROJECT LEAD
PL = Chapter(
    "project-lead", "2", "Project Lead",
    "A status, not a seat: you hold it because Exco signed off your MOU and the General Liaison recorded it. "
    "The Lead owns the Project's work; Branch Management still looks after the people on it.",
    card=[
        ("Conferred by", "The <b>MOU record</b> the General Liaison enters once National Exco sign your MOU off. No branch seat grants it."),
        ("Lasts", "As long as the Project does. One accepted MOU gives one Project."),
        ("You open", "Everything in Chapter 1, plus the <b>Operations Hub</b> to read (not the master tracker or Profiles)."),
        ("You write", "Your Project: overview, status, eligibility, ladder, team, Board columns, tracker, documents, Updates, Events and budget-plan submissions."),
        ("Also", "Objectives and Key Results for any unit, and standalone Action Points on any member, for as long as you hold the status."),
        ("Dashboard carries", "An MOU with no Project yet · volunteers waiting to join · your dated Tasks."),
    ])
PL.toc_note = "MOU route · creating a Project · team and Board · tracker and budget plan · ending and handing over"
PL.h2("How you become a Project Lead")
PL.flow([("Your idea", "written up as an MOU"), ("Author it offline", "with the right person (table)"), ("General Liaison", "routes it to Exco"),
         ("Exco sign off", "offline"), ("MOU record", "#MOU-0042 · signed copy"), ("Create your Project", "Projects Hub")])
PL.table(["If you are…", "Your MOU is worked up with…"], [
    ["A volunteer recruited at a branch", "Your <b>home</b> Branch Manager, whatever the Project's reach. Being in a Department does not change this."],
    ["Branchless, and in a Department", "That Department's Head."],
    ["Branchless, in no Department", "The General Liaison."],
    ["The General Liaison", "You author your own and go straight to Exco."],
    ["A member of National Exco", "You author your own and present it to the rest of Exco."],
], widths=["38%", "62%"])
PL.p("The drafting, review and signing all happen <b>offline</b>. The MOU sets your responsibilities, deliverables and KPIs. "
     "The platform holds only the <b>record</b>: who holds it, when Exco signed it off, its code and the signed copy. "
     "From the moment the record exists you are a Project Lead, and <i>an accepted MOU with no Project yet</i> waits on your Dashboard.")

PL.h2("Set the Project up")
PL.proc("Create your Project", when="You hold an unused MOU record (it shows on your Dashboard)",
        steps=[
            f"Open {path('National Centre', 'Projects Hub')}. The creation form appears only to someone holding an unused MOU.",
            "Choose the <b>MOU</b> it comes from, by its code. You are offered your own unused codes and nobody else's.",
            "Give it a <b>name</b> and say <b>what it is for</b>.",
            "Set its <b>eligibility</b>: which branches' volunteers may join, and whether branchless volunteers may. One branch makes a branch-scoped Project; every branch makes an open one.",
            "Set a <b>start date</b> and, if you like, a <b>target end date</b>. Both are information only: nothing is ever shown as late.",
            "Name the <b>ladder</b> it serves: any Pillars, Objectives and Key Results. All are optional. Naming a Key Result brings in its Objective and Pillar.",
            "Create it. It starts <i>Active</i>, its home is your branch, and the MOU duty leaves your Dashboard.",
        ],
        notes=["KPIs and targets are not typed here. They live on the MOU and you follow them in the <b>project tracker</b>.",
               "The ladder link changes no figures and gives nobody a duty. It just shows which Pillars and Objectives the Project serves."])
PL.proc("Write the overview and attach documents",
        steps=["On the Project's page, write the <b>overview</b>: what it is for, its goals and its audience. Every member reads it.",
               "Attach the Project's documents: <b>motivation and sustainability</b>, the <b>risk register and stakeholders</b>, and, at the end, the <b>reflection and close</b> sign-off.",
               "Remember who can see what. The tracker and documents are read by your team and anyone holding a seat. The <b>budget plan</b> and <b>spend</b> are read only by you, the seats that read everything and the plan's reviewer."])

PL.h2("Build and run the team")
PL.proc("Answer join requests", when="<i>Volunteers waiting to join</i> is in your Workflow (one row however many)",
        steps=["Open the Project's page. Waiting requests are seen only by you, your co-leads and the person asking.",
               "Approve or decline each. A reason is optional: you choose your team and owe nobody an explanation.",
               "To bring in someone from a branch outside the eligibility, <b>widen the eligibility first</b>. An invitation never overrides it."],
        notes=["Requests never lapse. Leaving one unanswered is a refusal that everyone can see.", "There is no cap on team size."])
PL.proc("Invite, label and remove members",
        steps=["<b>Invite</b> an eligible volunteer. They must accept it on their Dashboard, and you may withdraw it until then.",
               "Give members an optional <b>role</b> (for example <i>Logistics</i> or <i>Social media</i>). It is a label and grants nothing.",
               "<b>Remove</b> a member if you need to. They may ask to join again."])
PL.proc("Run the Board",
        steps=["Set up and own the Board's <b>columns</b>.",
               "Create Tasks and <b>assign</b> them to any member. Assigned Tasks need no acceptance. Set an <b>importance</b> of 1–3 on Tasks you create; it only orders the list.",
               "Edit or delete any Task. Leave Tasks <b>unowned</b> when you want a team member to pick them up.",
               "Give a Task a due date if it should appear on its owners' Dashboards."])
PL.proc("Add co-leads", when="You want help running the work",
        steps=["Pick any member of the Project Team and make them a co-lead. No MOU or Exco sign-off is needed.",
               "Remove a co-lead whenever you choose. National Exco can do this too, as backstop."],
        notes=["Co-leads may admit, invite and remove members, assign Tasks, own the Board's columns, write the overview, tracker and documents, keep the Updates and put Events on. Join requests reach their Dashboards too.",
               "Only the Lead holds what comes from the MOU: the home branch, status, eligibility, ladder, budget plan and OKR authorship."])

PL.h2("Track, budget and report")
PL.proc("Keep the project tracker", when="As the Project moves; nothing chases it",
        steps=["Open the tracker from the Project's page or from <i>My Projects</i> on your Dashboard.",
               "Record each <b>KPI</b> from your MOU as a current figure against its target. Add your own KPIs if they help.",
               "List <b>milestones</b> (named, dated, with a done tick) and <b>deliverables</b> (planned against actual)."],
        notes=["Nothing in the tracker is calculated or chased. An overdue milestone shows its date and nothing more."])
PL.proc("Submit a budget plan for review",
        steps=["In the tracker, start the <b>budget plan</b> from its template and fill it in line by line.",
               "<b>Submit it for review.</b> It goes to your home branch's <b>Finance Manager</b>, or to the <b>CFO</b> if your branch has none or the Project has no home.",
               "If it is <b>returned with a reason</b>, revise and resubmit. Every submission is kept.",
               "Once it is <b>accepted</b>, it is the Project's budget, shown against its spend. Spend reaches it through Branch spend Claims that name your Project."],
        notes=["The plan never lapses. It waits until it is accepted or returned.", "You read the plan and the spend. You do not write the books."])
PL.proc("Write an Update to the Project's log",
        steps=["On the Project's page, add an Update: a <b>title</b>, the <b>date</b> and the text. Neither title nor text may be empty.",
               "You may edit it later (it shows <i>edited</i>). Nobody deletes an Update."],
        notes=["The log is the Project's record of what happened and when. It owes no cadence and nothing goes red if it is quiet, but everyone can see when it was last written to."])
PL.proc("Put an Event on for the Project",
        steps=["On the Project's page, add the Event: title, date (and end date), times, place, an optional cap, and who may sign up (<b>the team</b> by default, or <b>anyone</b>).",
               "Name an organiser. It defaults to you. Anyone else you name must accept.",
               "No approval is needed. It is listed on the Project's page."])

PL.h2("Status, ending and handing over")
PL.table(["Status", "Means", "Consequence"], [
    [chip("Active"), "Where every Project starts.", "None."],
    [chip("Inactive", "amber"), "Dormant: it has lost momentum and needs a push.", "None. It reports momentum only."],
    [chip("On ice", "grey"), "Parked on purpose, to be picked up later.", "None."],
    [chip("Completed", "pink"), "Finished. Final.", "Closed to requests. Board, team and Updates become read-only. Open Tasks leave Dashboards. You may still attach the reflection and close document. The MOU stays used."],
    [chip("Cancelled", "pink"), "Stopped. Final.", "Same as Completed. Only National Exco can reopen a Project, to correct a mistake."],
], widths=["16%", "34%", "50%"])
PL.proc("End the Project",
        steps=["Set the status to <b>Completed</b> or <b>Cancelled</b>. The platform stamps the end date.",
               "Everyone still waiting to join or holding an invitation sees that the Project has ended.",
               "Attach the <b>reflection and close</b> document."],
        result="Your Project Lead status for this Project ends, and with it your OKR authorship unless you lead something else. Running the same thing again needs a new MOU and a new Project.")
PL.proc("Hand the Project to a successor",
        steps=["Your successor signs an MOU for the Project, which may be the same MOU you hand over, through the normal route.",
               "The General Liaison records it <b>against the existing Project</b>. That makes them its Lead, with a code of their own; earlier codes stay listed."],
        notes=["The person who authored your MOU cannot revoke your status. Only Exco can remove a Lead outright.",
               "A Project left with no Lead and no co-lead is closed to requests. Its team stays, and Exco decide its status."])
PL.box("cannot", "What stays outside the Lead", [
    "Writing the books, deciding Claims, or accepting your own budget plan.",
    "Publishing the Project to funders. That is National Exco and the General Liaison's decision.",
    "Creating a second Project from one MOU. Deleting a Project is Exco's, to correct a mistake.",
    "Branch matters: your team members' acceptance onto the platform, dormancy and deactivation stay with their Branch Management.",
    "Reading the master volunteer tracker or Profiles in the Operations Hub.",
])
PL.routine(["Answer join requests and invitations quickly.", "Keep the tracker's KPIs current against the MOU.",
            "Write an Update when something notable happens.", "Check the budget plan's state if you submitted one.",
            "Keep the status honest: Inactive or On ice if it has stalled.", "Use the Operations Hub's SOPs and Templates."])

# =====================================================================  03 DEPARTMENT HEAD
DH = Chapter(
    "department-head", "3", "Department Head",
    "You own, grow and organise one Department at national scale: Media, Tech, Research or Education. "
    "You own the work. Each member's branch still looks after them as a person.",
    card=[
        ("Appointed by", "National Exco, in the Users hub. Your MOU is authored directly by Exco."),
        ("Accounts to", "National Exco, through the General Liaison, in <b>Department reports</b>."),
        ("You open", "Your Department's whole hub · the Operations Hub, including the master volunteer tracker and Profiles · everything in Chapter 1."),
        ("You run", "From your Dashboard's <i>What you run</i>: join requests, invitations, the member list and inactive flags."),
        ("You write", "The front page's <i>what it is for</i>, the Department tracker, Department reports, Events, the hub's work, and Objectives and Key Results for any unit."),
        ("Dashboard carries", "Volunteers waiting to join · for the Tech Head, Feature ideas awaiting a decision · for Research, requests to take part in a Study."),
    ])
DH.toc_note = "What you run · members · tracker and reports · co-heads · Media, Tech, Research, Education"
DH.h2("Run membership from your Dashboard")
DH.p("Management lives on your <b>Dashboard</b> under <i>What you run</i>, not in the hub. It is repeated for each Department you head. "
     "Holding the seat makes you a member, so you cannot be marked inactive and you don't leave; you step down from the seat instead.")
DH.proc("Answer a request to join", when="<i>Volunteers waiting to join</i> is in your Workflow",
        steps=["Open <i>What you run</i> for the Department.", "Approve or decline each request. A reason is optional, and a declined volunteer may ask again.",
               "Requests never lapse. They stand on you (and on every co-head) until one of you answers."],
        notes=["Branch Management has no say, and National Exco do not admit members in your place: admitting someone is taking on their work."])
DH.proc("Invite, remove or mark a member inactive",
        steps=["<b>Invite</b> a volunteer from <i>What you run</i>. They must accept, and you can see the invitations you have sent.",
               "<b>Remove</b> someone who should not be there. They may ask again later.",
               "Mark a quiet member <b>inactive</b> in the Department. They keep membership and can read the hub but cannot write content. Only you (or a co-head) clear the flag."],
        notes=["The two axes don't touch: marking someone inactive here never feeds their branch's dormancy review, and branch dormancy never marks them inactive here.",
               "A deactivated account stays a member. You see it as deactivated and cannot undo that; only their Branch Management can."])

DH.h2("Front page, tracker and reports")
DH.proc("Keep the front page current",
        steps=[f"Open {path('Departments Hub')} and your Department's front page.",
               "Write <b>what it is for</b>, a short standing description. <i>What it is working on</i> fills itself from your Department's Objectives in the OKRs Hub, so keep those current instead.",
               "Put the Department's <b>Events</b> on from the front page (members by default, or anyone)."])
DH.proc("Keep the Department tracker",
        steps=["Open the tracker from the hub or your Dashboard. It is live even when the hub is under construction.",
               "Record each <b>KPI</b> from your MOU against its target, plus <b>milestones</b> and <b>deliverables</b> (planned against actual).",
               "When a new Head's MOU sets new targets, that Head revises the tracker."],
        notes=["There is no budget plan: a Department has no Budget of its own. Its spend is booked to the organisation under a category.",
               "Members and every seat-holder read it; only you (and Exco as backstop) write it. Nothing in it is chased."])
DH.proc("Write a Department report", when="Whenever you have something to account for; there is no deadline",
        steps=["Open the Department's <b>Reports</b> page. Its members do not see this page.",
               "Write the report as an Update: a title, the date and the account.",
               "It waits on the <b>General Liaison's</b> Dashboard until opened, and they raise what matters with Exco as an Agenda Point."],
        notes=["It is read by you, the General Liaison and National Exco only. The Departments directory shows when you last reported.",
               "Anything else you want Exco to discuss, including meeting invites, also goes through the General Liaison."])
DH.proc("Add co-heads",
        steps=["Choose any member of the Department and make them a co-head. No MOU or sign-off is needed.", "Remove them when you choose. Exco can too, as backstop."],
        notes=["Co-heads admit, invite, remove and mark inactive, assign work, write the hub, put Events on and write Department reports. Waiting requests reach their Dashboards too.",
               "Only you hold the MOU, the Department tracker, OKR authorship for any unit, and (for Tech) Super Admin. If you step down, co-heads keep the Department open to requests."])
DH.box("note", "A branchless volunteer wants to lead a Project", "If a branchless member of your Department wants Project Lead status, <b>work the MOU up with them</b> and pass it to the General Liaison, who routes it to Exco (Chapter 2).")

DH.h2("Working inside each Department")
DH.p("Every Department has a <b>front page</b> open to all members. Behind it is the Department's own work, which its members, its Head and the seats that read everything can enter. "
     "Members write content there; the Head runs it. Branch Management does not enter.")
DH.h3("Media")
DH.ul([
    "<b>Front page (everyone):</b> brand kit, templates, coverage log, photo and video library, the Content Request intake, and Media's Events.",
    "<b>Behind it (members):</b> content scheduler, content tracker, tasks and calendar.",
])
DH.proc("Answer a Content Request", who="Any Media member (the Head, co-heads and members alike)",
        steps=["Waiting requests are a shared duty on every Media member's Dashboard. The first person to answer clears it for all.",
               "<b>Accept</b> it and set the <b>scheduled publish date</b>, Media's promise. It sits beside the date the requester wanted, so a slipped date stays visible. Or <b>decline</b> it with a reason.",
               "The accepted request becomes a card on the <b>content tracker</b> (Not started, In progress, Done, Published). Members <b>opt in</b> to work on it freely and write their own Tasks under it.",
               "Opted-in members and the Head move the card. Set <b>Published</b> by hand after posting; the platform posts to no channel."],
        notes=["If the scheduled date passes before it is Published, it turns red for everyone opted in, or for whoever accepted it if nobody has.",
               "A member may also create content directly. It enters the tracker already accepted, with no requester."])
DH.h3("Research")
DH.proc("Run a Study on the Research board", who="Any Research member opens one and becomes its lead",
        steps=["Open the Research board behind the front page. It is a list of Studies with stage filters and a dossier beside it.",
               "Open a Study with its <b>question</b> (PICO form where it fits), <b>kind</b>, <b>methodology</b> and <b>ethics</b> (not needed, pending or approved, with the letter attached).",
               "Build the team. Members ask to take part, and <b>the lead or the Head</b> accepts. The lead may invite members (they must accept) and add co-leads.",
               "The team writes the Study's fields, log and documents and moves its stage. Keep the <b>log</b> running with what you find.",
               "It ends by reaching one of the Head's ending columns, such as <i>Published</i> or <i>Abandoned</i>. A Study is not deleted except by mistake."],
        notes=["The Head owns the board's columns and names a new lead if one leaves. Ethics is recorded, not enforced.",
               "Studies are read only behind the front page, because datasets and ethics files may hold participants' data. A Study that grows into an initiative becomes a Project through an MOU."])
DH.h3("Tech")
DH.ul([
    "The hub behind the front page is <b>under construction</b>. The front page and its <b>Feature ideas</b> box are live.",
    "The Tech Head decides Feature ideas. The waiting ideas show as <b>one row</b> in your Workflow, answerable from the row: <i>approve</i> (a note is optional) or <i>decline</i> (a reason is required). Delete only duplicates and misfires. While Tech has no Head, National Exco decide.",
    "The Tech Head holds <b>Super Admin by seat</b>: read access across every hub except the Meetings page and the Users hub (Chapter 14).",
    "Building Save7 OS is Tech's own work. It is not a Project, needs no MOU and confers no Project Lead status.",
])
DH.h3("Education")
DH.p("<b>Under construction.</b> Its front page, join requests, Department tracker and Reports page are live. The Head runs the Department from those, the Dashboard and the OKRs Hub until the rest is built. Only National Exco set and lift the under-construction mark.")
DH.box("cannot", "What stays outside the Head", [
    "Accepting volunteers onto the platform, dormancy reviews, deactivation and reactivation. These belong to Branch Management.",
    "Writing the Mission &amp; vision, Strategy or Pillars. Those are Exco's.",
    "Removing or renaming the Department. Departments are never removed; that is Exco's call.",
    "A Budget. Department spend is booked to the organisation under a category.",
])
DH.routine(["Clear <i>What you run</i>: requests, invitations, inactive flags.", "Keep the Department's Objectives and Key Results current.",
            "Update the Department tracker against your MOU.", "Write a Department report when there is something to account for.",
            "Answer Content Requests, Feature ideas or Study requests (your Department's intake).", "Put the Department's Events on its front page."])

ORDER = [V, PL, DH]
