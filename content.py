"""Page copy that is repeated in a list. Edit here, commit, and the site redeploys."""

EXAMPLES = [
    {
        "id": "invoices",
        "name": "Invoices",
        "by_hand": [
            "Copy order details into an invoice template",
            "Export it and attach it to an email",
            "Remember who has not paid",
            "Write each reminder yourself",
        ],
        "automated": [
            "A new order creates the invoice",
            "The customer receives it at once",
            "Unpaid invoices are tracked for you",
            "Reminders go out on the dates you choose",
        ],
    },
    {
        "id": "reports",
        "name": "Reports",
        "by_hand": [
            "Collect figures from several spreadsheets",
            "Paste them into one sheet",
            "Fix formulas and formatting",
            "Send the report when you find time",
        ],
        "automated": [
            "Figures are pulled from each source",
            "Totals are calculated the same way every time",
            "The report is laid out for you",
            "It arrives on schedule",
        ],
    },
    {
        "id": "data-entry",
        "name": "Data entry",
        "by_hand": [
            "Read each form or message",
            "Type the details into your records",
            "Check for typos and duplicates",
            "Chase missing information",
        ],
        "automated": [
            "Form answers go straight into your records",
            "Required fields are checked on entry",
            "Likely duplicates are flagged",
            "You review only the exceptions",
        ],
    },
    {
        "id": "follow-ups",
        "name": "Follow-ups",
        "by_hand": [
            "Scroll through chats to find new enquiries",
            "Reply one person at a time",
            "Note who to contact again",
            "Lose a few along the way",
        ],
        "automated": [
            "Each enquiry is logged as it arrives",
            "An acknowledgement is sent straight away",
            "Follow-ups by WhatsApp or email are scheduled",
            "You step in when a person is needed",
        ],
    },
]

SERVICES = [
    {
        "id": "ai-automation",
        "name": "AI Automation",
        "summary": "Find the right tasks to automate, then put AI-enabled tools and workflows to work.",
        "problems": ["Staff time lost to repetitive tasks", "Slow or missed follow-ups", "Work that depends on one person remembering"],
        "deliverables": ["A shortlist of suitable automation opportunities", "AI-enabled tools and workflows, set up and tested", "Guidance for the people who will use them"],
    },
    {
        "id": "websites",
        "name": "Website Creation and Hosting",
        "summary": "Professional websites and digital platforms that build trust and make you easy to reach.",
        "problems": ["No website, or one that no longer reflects the business", "Customers struggle to find or contact you", "Nobody is looking after hosting and updates"],
        "deliverables": ["Planning and design", "A built and tested website or platform", "Hosting and agreed upkeep"],
    },
    {
        "id": "business-intelligence",
        "name": "Business Intelligence",
        "summary": "Turn business information into insight you can act on.",
        "problems": ["Figures scattered across files and systems", "Reports that arrive too late to help", "Decisions made without clear measures"],
        "deliverables": ["Data analysis", "KPI and performance reporting", "Dashboards and decision support"],
    },
    {
        "id": "research",
        "name": "Business Research and Feasibility Studies",
        "summary": "Evidence to support a decision before you commit money to it.",
        "problems": ["A new product, market or venture with unknowns", "Little reliable information about the sector", "Investors or partners asking for proof"],
        "deliverables": ["Business, market and sector research", "Feasibility studies", "Evidence-led analysis and recommendations"],
    },
]

CHALLENGES = [
    "Growth has stalled and the reason is not clear",
    "Manual processes slow the team down",
    "Information is scattered, so decisions rest on guesswork",
    "Customers find it hard to discover, trust or reach the business",
    "A new idea or market needs evidence before investment",
]

ASSESSED = [
    "Strategy", "Sales and revenue", "Products and services", "Customers and client base",
    "Organisation and workforce", "Operations", "Finance and performance", "Marketing",
    "Systems and technology", "Data", "AI readiness",
]

STEPS = [
    ("Discover", "We learn about your business, your goals and what prompted you to get in touch."),
    ("Investigate", "We gather the facts: how work is done today, and what the figures show."),
    ("Diagnose", "We identify the underlying issues and where the opportunities are."),
    ("Strategise", "We agree priorities and recommend a practical way forward."),
    ("Design", "We shape the solution, with its scope, timeline and cost."),
    ("Deliver", "We support implementation, bringing in specialists where the work calls for it."),
    ("Optimise", "We review the results and improve what can be better."),
]

VALUES = [
    ("Evidence first", "Recommendations start from what is happening in your business."),
    ("Practical", "Advice comes with a route to putting it in place."),
    ("Outcome focused", "Work is judged by what it changes for you."),
    ("Plain spoken", "We explain things without jargon."),
]

# Shown on the About page only when "name" is filled in. Keep every claim accurate, and
# separate personal or collaborative experience from AZDIGIT GROUP projects.
FOUNDER = {"name": "", "role": "Founder", "bio": [], "experience": []}

NEEDS = {
    "consultation": "Book a consultation",
    "diagnostic": "Business Growth and Digital Readiness Assessment",
    "automation": "AI Automation",
    "websites": "Website Creation and Hosting",
    "intelligence": "Business Intelligence",
    "research": "Research or feasibility study",
    "enquiry": "General enquiry",
}
