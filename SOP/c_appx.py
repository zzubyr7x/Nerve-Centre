from lib import YES, PART, NO

TOC = [("appx-a", "A", "Who can do what"), ("appx-b", "B", "Who opens which hub and page"), ("appx-c", "C", "Glossary")]
Y, P, N = YES, PART, NO

COLS = ["Volunteer", "Project Lead", "Dept Head", "Branch Mgr", "Ops Mgr", "Finance Mgr", "General Liaison", "National Exco"]
ROWS = [
    ("grp", "Work and the ladder"),
    ("Own a Key Result; add yourself to any", [Y, Y, Y, Y, Y, Y, Y, Y]),
    ("Write Objectives and Key Results, any unit", [N, Y, Y, Y, Y, Y, Y, Y]),
    ("Write Mission &amp; vision, Strategy, Pillars", [N, N, N, N, N, N, N, Y]),
    ("Raise a standalone Action Point on anyone", [N, Y, Y, Y, Y, Y, Y, Y]),
    ("Put an Event on", [N, P, P, P, P, P, Y, P]),
    ("Publish an Announcement", [N, N, N, N, N, N, N, Y]),
    ("grp", "People and access"),
    ("Answer access requests", [N, N, N, P, P, P, Y, Y]),
    ("Deactivate or reactivate a volunteer", [N, N, N, P, P, P, P, Y]),
    ("Invite someone without the course", [N, N, N, N, N, N, Y, Y]),
    ("Move a volunteer between branches", [N, N, N, N, N, N, Y, Y]),
    ("Assign seats · grant Super Admin · delete accounts", [N, N, N, N, N, N, N, Y]),
    ("Add branches and Departments", [N, N, N, N, N, N, N, Y]),
    ("Admit members to a Project", [N, P, N, N, N, N, N, N]),
    ("Admit members to a Department", [N, N, P, N, N, N, N, N]),
    ("grp", "MOUs, records and approvals"),
    ("Author a branch volunteer's Project Lead MOU", [N, N, N, Y, N, N, N, N]),
    ("Sign off an MOU", [N, N, N, N, N, N, N, Y]),
    ("Enter an MOU record", [N, N, N, N, N, N, Y, Y]),
    ("Submit an SOP or Agreement draft", [N, N, N, N, Y, N, N, N]),
    ("Approve an SOP or Agreement draft", [N, N, N, N, N, N, P, P]),
    ("Edit the Operations Hub's content", [N, N, N, N, N, N, Y, P]),
    ("Log a Meeting · work the Action Point tracker", [N, N, N, N, N, N, Y, Y]),
    ("Raise a Resolution", [N, N, N, N, N, N, Y, Y]),
    ("Approve a Resolution", [N, N, N, N, N, N, N, P]),
    ("grp", "Money"),
    ("Lodge your own Claim", [Y, Y, Y, Y, Y, Y, Y, Y]),
    ("Decide a Claim (never your own)", [N, N, N, N, N, P, Y, Y]),
    ("Mark a Claim paid · post to the ledger", [N, N, N, N, N, N, Y, Y]),
    ("Review a Project's budget plan", [N, N, N, N, N, P, N, P]),
    ("Decide a Spend request", [N, N, N, N, N, P, Y, Y]),
    ("Set Budgets · keep Finance settings", [N, N, N, N, N, N, Y, Y]),
    ("grp", "Funders"),
    ("Give a funder its sign-in · publish a Project to funders", [N, N, N, N, N, N, Y, Y]),
]

NOTES = [
    "<b>Events:</b> a Project Lead for their Project; a Head for their Department; any of Branch Management for their branch; the COO, CEO and General Liaison for the nation (and as backstop). Any volunteer may organise an Event they accepted.",
    "<b>Branch Management:</b> their own branch only. The General Liaison deactivates branchless volunteers; Exco anyone.",
    "<b>Admitting members:</b> Lead and co-leads for a Project, Head and co-heads for a Department. Exco do not admit in a Head's place.",
    "<b>Approvals:</b> the COO holds the duty; the CEO and General Liaison may also approve an SOP. Operations Hub content is edited by the COO and CEO, not the CFO or CGO.",
    "<b>Resolutions:</b> approved by the CEO alone, except one removing or appointing a CEO, which takes a majority of the filled remaining Exco seats, never fewer than two. The person a Resolution concerns may also raise it.",
    "<b>Finance Manager:</b> own branch, never their own Claim, Spend requests below the threshold, budget plans of Projects homed at their branch. The CFO reviews the rest.",
    "The Advisory board while Advising holds Exco's everyday editing but none of its reserved acts (Chapter 13). Super Admin reads and writes nothing (Chapter 14).",
]

HUBS = ["Volunteer", "Project Lead", "Dept Head", "Branch Mgmt", "General Liaison", "Exco", "Advisory", "Super Admin"]
HROWS = [
    ("Dashboard", ["Own"] * 8),
    ("OKRs Hub", ["Read + own KRs", "Write", "Write", "Write", "Write", "Write", "Write / read", "Read"]),
    ("Projects Hub · Project pages", ["Read; Board if on team", "Own Project", "Read", "Read", "Read all", "Backstop", "Read all", "Read all"]),
    ("Departments Hub · front pages", ["Read"] * 8),
    ("A Department's hub (behind front page)", ["If a member", "If a member", "Own Dept", "—", "Read", "Enter, backstop", "Enter", "Read"]),
    ("A Department's Reports page", ["—", "—", "Own Dept", "—", "Read", "Read", "—", "—"]),
    ("Finance Hub", ["Your money", "Your money + own plan", "Your money", "Your money; FM decides", "Write", "Write", "Write / read", "Read"]),
    ("Operations Hub", ["—", "Read", "Read", "Read", "Read + edit", "Read (COO, CEO edit)", "Read", "Read"]),
    ("Ops › Volunteers tracker · Profiles", ["—", "—", "Read", "Read (all branches)", "Read", "Read", "Read", "Read"]),
    ("Ops › Compliance › Meetings", ["—", "—", "—", "—", "Read + log", "Read + log", "Read", "—"]),
    ("Ops › Compliance › Action Points", ["—", "—", "—", "—", "Work", "Work", "—", "—"]),
    ("Branch Centre (both seat hubs)", ["—", "—", "—", "Own branch", "Any branch", "Any branch", "Any branch", "Any branch"]),
    ("Users hub", ["—", "—", "—", "—", "Open", "Open", "—", "—"]),
]

GLOSS = [
    ("Access request", "A person's ask to be let in, sent once eligible at learn.save7.org. Names a branch or none, waits Pending until approved or rejected, and never lapses."),
    ("Action Point", "A job owed by named owners, with a mandatory due date. Raised off an Agenda Point or standing alone. Red when overdue."),
    ("Activity", "Recent / Quiet / Dormant, computed from Last seen. Information only."),
    ("Advisory board", "Former Exco members who keep working access, Advising or Observing."),
    ("Agenda Point", "One item of business at an Exco Meeting. May carry Action Points."),
    ("Agreement", "Save7's signed agreement with an outside organisation. Kept in Compliance. Not an MOU."),
    ("Board", "A set of columns holding cards moved by hand: a Project's Board, the Research board, Media's content tracker."),
    ("Branch", "A university chapter, and the way a volunteer joins. Active or inactive by momentum."),
    ("Branch Management", "A branch's Branch Manager, Operations Manager and Finance Manager, acting jointly over its people."),
    ("Budget", "An amount for a branch or category over a period. Reports spend; never blocks it."),
    ("Claim", "A fuel claim or a Branch spend line, lodged by the person themselves. Nobody decides their own."),
    ("Co-lead / co-head", "A team member the Lead or Head adds to run the work, without the MOU's powers."),
    ("Co-signatory", "A person, not a seat, who may sign manual outgoing payments. Two signatures are needed."),
    ("Content Request", "An ask for Media to make something. Accepted with a scheduled publish date, or declined with a reason."),
    ("Dashboard", "Your personal landing page: seven sections in a fixed order."),
    ("Department", "Media, Tech, Research or Education: a national portfolio of specialised work. Never removed."),
    ("Department tracker", "A Department's KPIs, milestones and deliverables against its Head's MOU."),
    ("Duty", "Anything you owe. Raised (stored, ticked done) or standing (computed from a situation)."),
    ("Event", "Something Save7 puts on at a place and date, belonging to a branch, Project, Department or the nation."),
    ("Feature idea", "A member's suggestion for Save7 OS, filed on Tech's front page and decided by the Tech Head."),
    ("Funder", "An outside organisation with a read-only sign-in to Projects published to funders."),
    ("Hub", "A named, gated section of the navigation. Fourteen in all."),
    ("Key Result", "A standing commitment with owners, a 0–100 progress claim, health, an optional target date and a log of Updates."),
    ("MOU", "An offline agreement between a role and its supervisor. Its platform record makes a Project Lead."),
    ("Objective", "A unit's commitment standing on one Pillar. No owner; progress is the mean of its Key Results. May be put on ice."),
    ("On ice", "Parked on purpose: an Objective or a Project status."),
    ("Open work", "Work you may take up without anyone deciding: unowned Key Results and Tasks, Content Requests (Media), open Projects and Events."),
    ("Pillar", "An organisation-wide focus area set by Exco. Retired Pillars are archived."),
    ("Profile", "One page per person, read by those who look after volunteers."),
    ("Project", "An initiative born of one signed-off MOU and owned by its Lead. Active, Inactive, On ice, Completed or Cancelled."),
    ("Project tracker", "A Project's KPIs, milestones, deliverables and budget plan against its MOU."),
    ("Resolution", "Exco's formal decision moving a seat at the top. Approved by the CEO."),
    ("Season", "A chapter of Save7's Strategy, declared by Exco. No fixed length."),
    ("Shell", "The one frame and navigation everyone gets, built from what they hold."),
    ("SOP", "A standard operating procedure. Drafted by Operations Managers, approved by the COO, read by seat-holders and Project Leads."),
    ("Spend request", "Approval asked for before spending, on the Google Form. Approved first by its lead, then by Finance."),
    ("Study", "A piece of Research Department research, and its card on the Research board."),
    ("Super Admin", "A status giving read access everywhere except the Meetings page and the Users hub."),
    ("Supporting units", "Units a Key Result relies on. Naming one obliges it to nothing."),
    ("Task", "Work under a Project or Content Request, with an optional due date and an importance of 1–3."),
    ("Under construction", "Exists and is shown, but not built yet. Parked, never closed."),
    ("Update", "One dated log entry with a title. Editable by its author, never deleted."),
    ("Volunteer", "The base layer of every account, with five writes of its own."),
]


def _matrix():
    h = '<div class="legend"><span>' + YES + ' Yes</span><span>' + PART + ' Within a scope (see notes)</span><span>' + NO + ' No</span></div>'
    h += '<table class="tbl matrix"><colgroup><col style="width:30%">' + "".join('<col style="width:8.75%">' for _ in COLS) + "</colgroup>"
    h += "<thead><tr><th>Act</th>" + "".join(f"<th>{c}</th>" for c in COLS) + "</tr></thead><tbody>"
    for r in ROWS:
        if r[0] == "grp":
            h += f'<tr><td class="grp" colspan="{len(COLS) + 1}">{r[1]}</td></tr>'
        else:
            h += f"<tr><td>{r[0]}</td>" + "".join(f"<td>{c}</td>" for c in r[1]) + "</tr>"
    h += "</tbody></table>"
    h += '<div class="box note"><div class="box-t">Notes</div><div class="box-b"><ul>' + "".join(f"<li>{n}</li>" for n in NOTES) + "</ul></div></div>"
    return h


def _hubs():
    h = '<table class="tbl matrix"><colgroup><col style="width:24%">' + "".join('<col style="width:9.5%">' for _ in HUBS) + "</colgroup>"
    h += "<thead><tr><th>Hub or page</th>" + "".join(f"<th>{c}</th>" for c in HUBS) + "</tr></thead><tbody>"
    for name, cells in HROWS:
        h += f"<tr><td>{name}</td>" + "".join(f'<td style="font-size:7pt">{c}</td>' for c in cells) + "</tr>"
    h += "</tbody></table>"
    h += ('<div class="box note"><div class="box-t">Reading the table</div><div class="box-b"><ul>'
          "<li>A hub or page you cannot open is <b>left out of your navigation</b>. A link to it opens a plain notice.</li>"
          "<li>Holding Project Lead status opens the Operations Hub to read. Department Heads read it by seat.</li>"
          "<li>Every member reaches the Finance Hub, but plain volunteers see only <b>Your money</b>.</li>"
          "<li>Advisory: Advising writes where Exco write day to day; Observing reads. Neither opens Users or the Action Point tracker.</li>"
          "<li>SOPs are read by everyone with a seat or Project Lead status, never by plain volunteers.</li>"
          "</ul></div></div>")
    return h


def render():
    gl = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in GLOSS)
    return (
        f'<section class="appx" id="appx-a"><div class="appx-label">Appendix A</div><h1>Who can do what<span class="pd">.</span></h1>'
        f'<p class="lede">The main acts on Save7 OS by seat. A seat holds everything in the Volunteer column as well.</p>{_matrix()}</section>'
        f'<section class="appx" id="appx-b"><div class="appx-label">Appendix B</div><h1>Who opens which hub and page<span class="pd">.</span></h1>'
        f'<p class="lede">Branch Mgmt covers the Branch Manager, Operations Manager and Finance Manager.</p>{_hubs()}</section>'
        f'<section class="appx" id="appx-c"><div class="appx-label">Appendix C</div><h1>Glossary<span class="pd">.</span></h1>'
        f'<p class="lede">The words Save7 OS uses, each with one meaning.</p><dl class="gloss">{gl}</dl></section>'
    )
