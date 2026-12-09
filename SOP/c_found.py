from lib import Chapter, path, chip

F = Chapter(
    "foundations", "F", "Foundations for every seat",
    "Read this first, whatever you hold. How you get in, how the platform is laid out, what your Dashboard "
    "is telling you, and the ground rules every seat works by.",
    label="Part 1 · Everyone", accent="teal", kind="part",
)

# ---------------------------------------------------------------- getting in
F.h2("Getting in: two doors, one Sign-in page")
F.p("Nobody creates an account on Save7 OS. There are exactly two ways in, and both arrive at the same "
    "<b>Sign-in page</b> at <b>os.save7.org</b>. The page has one sign-in and no role buttons: you cannot choose "
    "to be a Branch Manager at the door. What you see after signing in depends only on the state of the account "
    "behind the address you used.")
F.flow([("Do the course", "learn.save7.org, any Google account"), ("Become eligible", "Beginner Level today; learn sets the rule"),
        ("Ask for access", "name your branch, or none"), ("Pending", "waits until answered; never lapses"),
        ("Approved", "on a Save7 address"), ("Dashboard", "where you always land")],
       caption="Door 1, the course. Door 2, an invitation, skips the course and nothing else.")
F.proc("Ask for access (new volunteer)", who="Anyone who has finished the course's eligibility rule",
       when="After you are eligible at learn.save7.org",
       steps=[
           "Go to the Sign-in page and sign in with <b>the same Google address you did the course on</b>, whether that is a Save7 or a personal address.",
           "You reach <b>Ask for access</b>. It checks the course first. If you are not eligible yet, there is no form; finish the course and come back.",
           "Choose <b>your branch</b> (your university chapter) or <b>none</b>. That is all the request carries. Your name and address come from your account.",
           "Send it. You now see a waiting screen with the branch you chose, when you asked and who will answer.",
           "<b>Nothing will email you.</b> Sign in again later to check. While you wait you may withdraw the request. To change the branch, withdraw it and ask again.",
           "If you asked from a personal address and are approved, the Sign-in page shows the <b>Save7 address</b> your account now lives on. Sign in with that address from now on.",
       ],
       result="Your branch's Branch Management (or the General Liaison, if you chose no branch) approves you and you land on your Dashboard. If you are rejected you see the reason and may ask again, choosing a different branch if you like.")
F.proc("Claim an invitation", who="Someone National Exco or the General Liaison has invited",
       steps=[
           "Open the registration link you were sent. It opens the Sign-in page with your invited Save7 address already filled in.",
           "Sign in on that address. The first sign-in claims the approval; the link does not expire and is not used up.",
           "You arrive <b>already approved</b> and land on your Dashboard. Until a branch is set you are branchless and the General Liaison looks after you; ask for your branch to be set if you belong to one.",
       ])
F.table(["What the Sign-in page finds", "What you see"], [
    ["An approved account", "Your Dashboard."],
    ["No account on this address", "<b>Ask for access</b>, which checks the course first."],
    ["A request still <i>Pending</i>", "A waiting screen. Sign in again to check."],
    ["A personal address whose request was approved", "The Save7 address your account lives on, with an instruction to sign in with it."],
    ["A <i>Rejected</i> request", "The reason, if one was given, and a way to ask again."],
    ["A deactivated account", "One plain screen naming who can reactivate you."],
    ["A deleted account", "Treated as no account: you may ask for access like anyone."],
], widths=["42%", "58%"])

# ---------------------------------------------------------------- map
F.h2("The Shell and the map of hubs")
F.p("There is <b>one Shell</b> (the frame and navigation around every page) and everyone gets it. What appears in it "
    "is built from every seat and status you hold, so someone with two seats sees both together. A hub you cannot "
    "open is <b>left out</b>, never shown greyed. Opening a page never changes who you are.")
F.raw('''<div class="map">
<div class="hubcard"><div class="hn">Dashboard</div><div class="hw">Personal · everyone</div><div class="hd">Where you land. Your duties, not a hub.</div></div>
<div class="hubcard pinkb"><div class="hn">OKRs Hub</div><div class="hw">Every member</div><div class="hd">Mission &amp; vision, Strategy, Pillars, Objectives, Key Results, Latest updates.</div></div>
<div class="hubcard"><div class="hn">Finance Hub</div><div class="hw">Every member, gated by page · the CFO's</div><div class="hd">Your money for everyone; the books for those who write them.</div></div>
<div class="hubcard pinkb"><div class="hn">Operations Hub</div><div class="hw">Seats and Project Leads · the COO's</div><div class="hd">Volunteers, Branches, Events, SOPs, Compliance.</div></div>
<div class="hubcard"><div class="hn">National Centre</div><div class="hw">Every member · menu only</div><div class="kids"><span class="chip">Projects Hub</span><span class="chip">Departments Hub</span><span class="chip pink">Media</span><span class="chip pink">Tech · building</span><span class="chip pink">Research</span><span class="chip pink">Education · building</span></div></div>
<div class="hubcard pinkb"><div class="hn">Branch Centre</div><div class="hw">Branch Management, own branch · menu only</div><div class="kids"><span class="chip">Branch Managers</span><span class="chip">Branch Operations Managers</span></div></div>
<div class="hubcard"><div class="hn">Users</div><div class="hw">National Exco and General Liaison only</div><div class="hd">Who has access: User approval and Funders.</div></div>
<div class="hubcard pinkb" style="grid-column: span 2"><div class="hn">How to read the map</div><div class="hd">Six hubs sit at the top level, and eight sit under the two Centres: fourteen in all. National Centre and Branch Centre are menus with no page of their own. The Departments Hub does have a page: the directory of Departments. A hub marked <b>building</b> is <i>under construction</i>. It exists and you can see it, but its page says it is not built yet.</div></div>
</div>''')
F.ul([
    "<b>Pages are gated too.</b> A page inside a hub can be tighter than the hub (for example the Meetings page in Operations). If you cannot open it, it is not listed.",
    "<b>Links still tell the truth.</b> If someone sends you a link to a page you cannot open, you see a plain notice saying it is not a page you open. You do not get a fake “not found”.",
    "<b>An Event's page sits outside every hub</b>, so any member who has the link can read it.",
    "Appendix B lists, hub by hub and page by page, who opens what.",
])

# ---------------------------------------------------------------- dashboard
F.h2("Your Dashboard: seven sections, always in this order")
F.p("Everyone lands on their Dashboard at every sign-in. It is the same surface for a first-year volunteer and the CEO; "
    "what differs is what falls to you. Each hub declares the duties it raises and who is the lowest level that can act on them. "
    "Your Dashboard shows whatever lands on you. Empty sections are hidden, except <i>Workflow</i>, which says when it is empty, "
    "and <i>My Projects</i>, which points you to the Projects Hub.")
F.raw('''<div class="dash">
<div class="ds"><div class="dn">1</div><div class="dt">Workflow</div><div class="dd">Everything you owe in <b>one list</b>, ordered: overdue first (longest overdue at the top, in red), then soonest due, then undated standing duties by age. Each row is labelled by the seat or source it came through, and you can filter by seat. You tick Action Points and Key Results done here.</div></div>
<div class="ds"><div class="dn">2</div><div class="dt">Announcements</div><div class="dd">Notices from National Exco that are still in force. Never a duty and never above Workflow.</div></div>
<div class="ds"><div class="dn">3</div><div class="dt">What you run</div><div class="dd">Department Heads only: each Department's member list, inactive flags and sent invitations.</div></div>
<div class="ds"><div class="dn">4</div><div class="dt">Waiting on others</div><div class="dd">Things you started that someone else must act on: your Claims, your requests to join, your Content Requests, your Feature ideas, standalone Action Points you raised.</div></div>
<div class="ds"><div class="dn">5</div><div class="dt">Your events</div><div class="dd">Events you have signed up to, until the date passes, and the upcoming Events you organise, with sign-up counts.</div></div>
<div class="ds"><div class="dn">6</div><div class="dt">My Projects</div><div class="dd">Projects you lead and Projects whose team you sit on, by name, status and your place on each. Ended ones fold into <i>Finished</i>.</div></div>
<div class="ds"><div class="dn">7</div><div class="dt">You in the organisation</div><div class="dd">Your branch, seats, Departments and any inactive flag: the one place all your seats are listed.</div></div>
</div>''')
F.box("note", "Two kinds of duty", "A <b>raised</b> duty is a stored item you tick done: an Action Point, a Key Result you own, a dated Task. "
      "A <b>standing</b> duty comes from a situation you are responsible for, such as volunteers waiting to join your Project. "
      "There is nothing to tick: it disappears when the situation is dealt with. Standing duties are grouped, so three volunteers waiting gives you one row, not three. "
      "When a duty is shared (for example by a branch's three managers), any one of you acting clears it for all.")

# ---------------------------------------------------------------- ladder
F.h2("The ladder: from mission to the work you own")
F.p("The OKRs Hub is open to every member, so anyone can see how their work connects to why Save7 exists. Read it from the top down:")
F.raw('''<div class="ladder">
<div class="rung"><div class="rn">Mission &amp; vision</div><div class="rd">One standing statement of what Save7 exists to do. Written and edited in place by National Exco.</div></div>
<div class="rung"><div class="rn">Strategy · Season</div><div class="rd">How Save7 pursues the mission right now. Exco write one per <b>Season</b>; a Season has no fixed length, and past ones stay visible.</div></div>
<div class="rung"><div class="rn">Pillars</div><div class="rd">Organisation-wide focus areas set by Exco (for example Help patients, Nimble operations). A theme with no owner and no progress.</div></div>
<div class="rung"><div class="rn">Objectives</div><div class="rd">A unit's commitment (a branch, a Department or the nation), standing on exactly one Pillar. No owner; its progress is the average of its Key Results.</div></div>
<div class="rung"><div class="rn">Key Results</div><div class="rd">The commitments that move an Objective. They have <b>owners</b>, a 0–100 progress claim, a health reading and an optional target date.</div></div>
<div class="rung"><div class="rn">Projects</div><div class="rd">May name any Pillars, Objectives or Key Results they serve. The link is a signpost and moves no figure.</div></div>
</div>''')
F.h3("Which is which? Five things that look alike")
F.table(["Thing", "What it is", "Has a date?", "Who owns it"], [
    ["Key Result", "A standing commitment with a progress bar and health", "Optional; red once passed", "Its owners (anyone may add themselves)"],
    ["Action Point", "A discrete job, raised off a Meeting or standing alone", "Always; red once passed", "One or more people, or a branch's Branch Management"],
    ["Task", "Work under a Project or an accepted Content Request", "Optional; only dated Tasks reach the Dashboard", "Its owners, by default whoever created it"],
    ["Event", "Something Save7 puts on at a place and date", "Yes, but nothing is owed", "One organiser; people sign up"],
    ["Update", "One dated log entry: title and text", "Dated when written", "Its author; it is evidence, never deleted"],
], widths=["15%", "37%", "24%", "24%"])

# ---------------------------------------------------------------- ground rules
F.h2("Ten ground rules the platform keeps")
F.table(["#", "Rule", "What it means for you"], [
    ["1", "<b>Nothing emails anyone.</b>", "The Dashboard is the only place anything reaches you. Make opening it a habit. Tell people offline when they need to sign in."],
    ["2", "<b>Requests never lapse.</b>", "Access requests, join requests, SOPs, Agreement drafts, budget plans, Spend requests and Resolutions all wait until a person answers. Not answering is visible."],
    ["3", "<b>Only a passed date goes red.</b>", "Action Points, Key Results, Agreement renewals and Content Requests go red when their date passes. Nothing else chases: no Update is ever late, and a milestone that slips is not flagged."],
    ["4", "<b>No hours, no attendance.</b>", "Contribution is the work you own and finish, never time spent. Proof of service for outsiders is written by a person, offline."],
    ["5", "<b>Updates are evidence.</b>", "Their author may edit them (they show <i>edited</i>), but nobody deletes one."],
    ["6", "<b>Deleting corrects a mistake.</b>", "It is never the way to cancel, decline or end something. Use cancel, withdraw, decline or the Completed / Cancelled status instead."],
    ["7", "<b>Taking is the act.</b>", "Add yourself as owner of a Key Result, take an unowned Task, or sign up to an Event: no approval is needed."],
    ["8", "<b>The branch owns the person; the Lead or Head owns the work.</b>", "Branch Management accepts and looks after volunteers. Project Leads and Department Heads decide who works with them."],
    ["9", "<b>One holder per seat.</b>", "Giving a seat that is already held is a handover. Exco seats and the Advisory board move only by Resolution."],
    ["10", "<b>Money: the decision is the check.</b>", "Nobody decides their own Claim. Budgets report and never block. A missing co-signature is flagged, not refused."],
], widths=["5%", "33%", "62%"])
F.box("note", "What stays offline", "Drafting and signing MOUs, negotiating Agreements, drafting SOPs, the discussion in Exco's room, "
      "contacting dormant volunteers and helping people from outside Save7. The platform keeps the <b>record</b> of these things: "
      "the signed copy, the decision, the outcome.")
