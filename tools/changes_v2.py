"""Version 2: extra changes on top of tools/changes.py, built into site-v2/ by
    python -I tools/apply_changes.py v2
Every fact on the new pages comes from the original thetherapyeffect.ca (fees, hours, insurers,
interpreters, IFHP, approach, "no diagnosis needed", crisis lines). No new claims.
"""

BOOK = "https://thetherapyeffect.janeapp.com/"
V2 = "Version 2"

# ---------------------------------------------------------------- home: "What feels familiar?" chooser
CHOOSER = [
    ("Anxiety and worry", "Your mind won’t switch off.", "/anxiety-therapy"),
    ("Low mood", "Tired all the time, and nothing feels good.", "/depression-therapy"),
    ("Burnout and stress", "Running on empty at work, school or home.", "/burnout-therapy"),
    ("Kids and teens", "Your child is anxious, angry or pulling away.", "/services#children"),
    ("Confidence", "A harsh inner critic, and saying yes to everyone.", "/services#esteem"),
    ("School pressure", "Deadlines, exams and never feeling good enough.", "/services#academic"),
    ("Hard experiences", "Something happened, and you still feel on edge.", "/services#trauma"),
    ("Culture and identity", "Tired of explaining yourself.", "/services#bipoc"),
    ("New to Canada", "Far from family and starting over.", "/services#settlement"),
    ("Youth and the law", "A young person facing charges or court.", "/services#youth-justice"),
    ("Disability and neurodiversity", "Tired of fighting systems that weren’t built for you.", "/services#disability"),
    ("Not sure yet?", "Book the free call, and we’ll figure it out together.", BOOK),
]
CHOOSER_HTML = (
    '<section class="bg-paper" {chg}><div class="container-page py-10 md:py-14">'
    '<h2 class="font-display text-3xl text-forest md:text-4xl">What feels familiar?</h2>'
    '<p class="mt-4 max-w-3xl text-ink-soft">Pick what sounds like you. Not sure? That’s okay. We can figure it out together in the free call.</p>'
    '<ul class="mt-8 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">' + "".join(
        '<li><a class="choose-tile flex h-full flex-col rounded-2xl border border-line bg-cream px-4 py-3 no-underline" href="%s">'
        '<span class="choose-title font-semibold text-forest">%s<span class="choose-arrow" aria-hidden="true">→</span></span>'
        '<span class="mt-1 text-ink-soft">%s</span></a></li>' % (href, title, line)
        for title, line, href in CHOOSER) +
    '</ul></div></section>')

# ---------------------------------------------------------------- footer: directory badges (were "Find us" mid-page)
DIRECTORIES = [
    ("Psychology Today", "https://www.psychologytoday.com/ca/therapists/omer-berih-brampton-on/1892948"),
    ("Black Mental Health Canada", "https://blackmentalhealth.ca"),
    ("Counselling Connections", "https://counsellingconnections.ca/therapist/86a52343-0d92-4bdd-b654-7c976d46e430"),
    ("Heads Up Guys", "https://headsupguys.org/therapist/omer-berih/"),
    ("Google Business Profile", "https://share.google/HDUHzg4Vjh9LVU9kv"),
]
FOOTER_BADGES = (
    '<div class="mt-6" {chg}><p class="text-xs font-semibold tracking-[0.16em] text-cream/60 uppercase">Find me on</p>'
    '<ul class="mt-3 flex flex-wrap gap-2">' + "".join(
        '<li><a class="inline-block rounded-full border border-white/10 px-3 py-1.5 text-sm text-cream/90 no-underline hover:text-cream" href="%s" target="_blank" rel="noreferrer">%s</a></li>' % (u, n)
        for n, u in DIRECTORIES) + '</ul></div>')

CHIP = '<li class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm text-ink">%s</li>'
CHIP_BOLD = '<li class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm font-semibold text-ink">%s</li>'
OLD_CHIPS = ["Registered Social Worker · OCSWSSW #862474", "Direct billing: Sun Life, Medavie Blue Cross", "IFHP accepted",
             "Interpreters in 8+ languages", "7 days a week, 8 a.m. to 10 p.m.", "Online anywhere in Ontario"]
NEW_CHIPS = ["Registered Social Worker · OCSWSSW #862474", "7 days a week, 8 a.m. to 10 p.m.", "Direct billing: Sun Life, Medavie Blue Cross",
             "IFHP accepted", "Interpreters in 8+ languages", "Online anywhere in Ontario"]

CHANGES_V2 = [
    {"page": "index", "label": "V2 · Trust strip: hours moved to second, all chips bold",
     "html_find": "".join(CHIP % t for t in OLD_CHIPS), "html_new": "".join(CHIP_BOLD % t for t in NEW_CHIPS),
     "why": V2 + ": hours are a top question (people work 9 to 5), so they come right after the credential. Bold makes the proof points catch the eye."},
    {"page": "index", "label": "V2 · “Areas of focus” (12 cards) becomes a “What feels familiar?” chooser",
     "section_with": "Areas of focus", "html_new": CHOOSER_HTML,
     "why": V2 + ": the 12 cards were a quarter of the page, and all 12 “Read more” links went to the same page. Now one line per feeling, linking to real pages. The IFHP card is gone (it’s in the newcomer section)."},
    {"page": "index", "label": "V2 · “Therapy that fits around your life” removed (hours and fees already in the trust strip)",
     "section_with": "Therapy that fits around your life", "html_new": "",
     "why": V2 + ": hours were on the home page 3 times. The trust strip and footer keep them, and the steps section keeps the session lengths and prices."},
    {"page": "index", "label": "V2 · “Use your workplace benefits” band merged into the trust strip",
     "section_with": "Use your workplace benefits", "html_new": "",
     "why": V2 + ": insurance was said twice. The trust strip already shows direct billing and IFHP, and gets the coverage-check line below."},
    {"page": "index", "label": "V2 · Coverage-check line added to the trust strip",
     "html_find": "Online anywhere in Ontario</li></ul>",
     "html_new": 'Online anywhere in Ontario</li></ul><p class="mt-4 text-ink-soft" {chg}>Your work benefits may cover it. Tell me your insurer when you book, and I’ll check. <a class="font-semibold text-forest underline-offset-4 hover:underline" href="/fees">See fees</a></p>',
     "why": V2 + ": keeps the money reassurance from the removed benefits band, in one line."},
    {"page": "index", "label": "V2 · “Find us” section removed from the middle of the page",
     "section_with": "Find us", "html_new": "",
     "why": V2 + ": those links sent visitors away to other websites right before the booking steps. They now live in the footer."},
    {"page": "*", "label": "V2 · Directory links as small badges in the footer",
     "html_find": '<div class="mt-6"><a class="btn bg-rust text-[#fffaf4]"',
     "html_new": FOOTER_BADGES + '<div class="mt-6"><a class="btn bg-rust text-[#fffaf4]"',
     "why": V2 + ": third-party proof where people look for it (the footer), like the strongest competitor sites, without pulling them off the page mid-funnel."},
]

# ---------------------------------------------------------------- concern pages
HOW_I_WORK = [  # from the original About / Services / What to Expect pages, in plain words
    ("We start with you", "What you want to be different comes first. We set goals together and check in on what’s helping."),
    ("Your whole story counts", "Culture, faith, family and identity can be part of the work, if you want them to be."),
    ("Built on what already works", "We build on the strengths you already have, not just the problems."),
    ("At your pace", "You never have to share more than you want. Nothing is forced."),
]
PRACTICAL = [
    ("Online, anywhere in Ontario", "Video sessions from home. You need to be in Ontario during the session."),
    ("Evenings and weekends", "7 days a week, 8 a.m. to 10 p.m. ET, subject to availability."),
    ("Clear prices", "Free 15-minute call. 60-minute assessment $199.99. 45-minute sessions $119.99."),
    ("Benefits and IFHP", "Sun Life, Medavie Blue Cross and TELUS eClaims plans may cover it, depending on your plan. IFHP accepted."),
    ("Therapy in your language", "Interpreters in Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa, Yoruba and more. $24.99 per paid session."),
    ("Not a crisis service", "In danger? Call 911. Call or text 988 for suicide crisis support."),
]
STEPS = [
    ("Book a free call", "In 15 free minutes, get your questions answered and know if this is right for you."),
    ("Get a clear plan", "In 60 minutes ($199.99) we map out what’s going on and what you want to change."),
    ("Start feeling the difference", "45 focused minutes ($119.99) of real talk therapy, with the same therapist every time."),
]
CONCERNS = [("Anxiety and worry", "/anxiety-therapy"), ("Low mood", "/depression-therapy"), ("Burnout and stress", "/burnout-therapy")]
NO_MEDS = ("Do you prescribe medication?", "No. I don’t prescribe medication or give formal diagnoses. If you need either, your family doctor can help, and therapy can work alongside it.")


def cards(items, cols="sm:grid-cols-2 lg:grid-cols-4", bg="bg-paper"):
    return ('<div class="mt-8 grid gap-4 %s">' % cols + "".join(
        '<div class="rounded-card border border-line %s p-6"><h3 class="font-display text-2xl text-forest">%s</h3><p class="mt-3 text-ink-soft">%s</p></div>' % (bg, t, d)
        for t, d in items) + '</div>')


def page(slug, h1, promise, familiar, show_up, changes, faq, title, description, why):
    related = "".join('<li><a class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm text-ink no-underline hover:bg-cream-deep" href="%s">%s</a></li>' % (u, t)
                      for t, u in CONCERNS if u != "/" + slug)
    related += '<li><a class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm text-ink no-underline hover:bg-cream-deep" href="/services">All services</a></li>'
    faq_html = "".join(
        '<details class="group px-5 py-4"><summary class="cursor-pointer list-none font-semibold text-forest marker:content-none [&amp;::-webkit-details-marker]:hidden">'
        '<span class="flex items-start justify-between gap-4">%s<span aria-hidden="true" class="text-rust group-open:rotate-45">+</span></span></summary><p class="mt-3 text-ink-soft">%s</p></details>' % qa
        for qa in faq)
    body = (
        # hero
        '<section class="bg-paper" {chg}><div class="container-page py-12 md:py-14">'
        '<p class="text-xs font-semibold tracking-[0.18em] text-rust uppercase">Online therapy in Ontario</p>'
        '<h1 class="mt-3 max-w-3xl font-display text-3xl leading-[1.15] text-forest sm:text-4xl md:text-5xl">%s</h1>'
        '<p class="mt-5 max-w-2xl font-display text-xl text-forest italic md:text-2xl">%s</p>'
        '<div class="mt-6 flex flex-wrap gap-3"><a class="btn btn-accent" href="%s">Book your free 15-minute call</a><a class="btn btn-ghost" href="/fees">See fees</a></div>'
        '<p class="mt-3 text-sm text-muted">No referral or diagnosis needed.</p></div></section>' % (h1, promise, BOOK) +
        # sound familiar
        '<section class="bg-cream"><div class="container-page grid gap-10 py-10 md:grid-cols-2 md:py-14">'
        '<h2 class="font-display text-3xl text-forest md:text-4xl">Sound familiar?</h2><p class="text-lg text-ink-soft">%s</p></div></section>' % familiar +
        # how it shows up
        '<section class="bg-paper"><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">How it can show up</h2>'
        '<p class="mt-4 max-w-3xl text-ink-soft">Everyone is different. Some of these may feel familiar.</p>' + cards(show_up, bg="bg-cream") + '</div></section>' +
        # what can change
        '<section class="bg-forest text-cream"><div class="container-page grid gap-10 py-10 md:grid-cols-2 md:py-14">'
        '<h2 class="font-display text-3xl md:text-4xl">What we work toward</h2><ul class="grid gap-3 text-cream/90">' +
        "".join('<li class="rounded-2xl border border-white/10 px-4 py-3">%s</li>' % c for c in changes) + '</ul></div></section>' +
        # how I work
        '<section class="bg-paper"><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">How I work</h2>' + cards(HOW_I_WORK, bg="bg-cream") + '</div></section>' +
        # first steps
        '<section class="bg-cream"><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">Getting started is simple</h2>'
        '<ol class="mt-8 grid gap-4 md:grid-cols-3">' + "".join(
            '<li class="rounded-card border border-line bg-paper p-6"><p class="font-display text-3xl text-rust">0%d</p><h3 class="mt-2 font-display text-2xl text-forest">%s</h3><p class="mt-2 text-ink-soft">%s</p></li>' % (i, t, d)
            for i, (t, d) in enumerate(STEPS, 1)) + '</ol></div></section>' +
        # practical details
        '<section class="bg-paper"><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">The practical details</h2>' +
        cards(PRACTICAL, cols="sm:grid-cols-2 lg:grid-cols-3", bg="bg-cream") + '</div></section>' +
        # FAQ
        '<section class="bg-cream"><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">Questions</h2>'
        '<div class="mx-auto mt-8 max-w-3xl divide-y divide-line rounded-card border border-line bg-paper">' + faq_html + '</div></div></section>' +
        # related + final call
        '<section class="bg-paper"><div class="container-page py-10 md:py-14"><h2 class="font-display text-2xl text-forest">Related</h2>'
        '<ul class="mt-4 flex flex-wrap gap-2">' + related + '</ul>'
        '<div class="mt-10 flex flex-col items-start gap-4 rounded-card bg-forest px-6 py-8 text-cream md:flex-row md:items-center md:justify-between">'
        '<div><p class="font-display text-2xl">You don’t need to have everything figured out to begin.</p>'
        '<p class="mt-2 text-cream/90">Say the things you’ve always wanted to say, knowing they stay between us.</p></div>'
        '<a class="btn bg-rust text-[#fffaf4]" href="%s">Book your free 15-minute call</a></div></div></section>' % BOOK)
    return {"slug": slug, "title": title, "description": description, "body": body, "faq": faq, "why": why}


NEW_PAGES = [
    page("anxiety-therapy",
         "Anxiety therapy online in Ontario",
         "Quiet the racing thoughts, ride out panic, and get your life back from worry.",
         "Your mind is always one step ahead, and never in a good way. You check your phone for the reply that hasn’t come, go over what you said in the meeting, and lie awake at 2 a.m. planning for things that may never happen. It’s exhausting, and it’s hard to explain to anyone else.",
         [("In your thoughts", "Worst-case thinking, and going over the same worry again and again."),
          ("In your body", "A tight chest, racing heart, upset stomach, or trouble sleeping."),
          ("In what you do", "Avoiding things, putting them off, or checking again and again."),
          ("In your day", "Worry gets in the way of sleep, work, school or relationships.")],
         ["Fall asleep without replaying the day", "Handle panic when it comes, instead of fearing it",
          "Say yes to things worry used to stop", "Feel steadier at work, at school and with people"],
         [("Is my anxiety bad enough for therapy?", "You don’t have to wait until it’s bad. If worry is getting in the way of sleep, work, school or relationships, that’s reason enough. You don’t need a diagnosis to start."),
          ("Can online therapy help with anxiety?", "Research shows video therapy can work about as well as in person for many concerns, like anxiety. You also skip the commute and the waiting room."),
          NO_MEDS],
         "Anxiety Therapy Online in Ontario | The Therapy Effect",
         "Quiet the racing thoughts and ride out panic. Online anxiety therapy anywhere in Ontario with Omer Berih, MSW, RSW. Free 15-minute call.",
         V2 + ": a page just for anxiety, modelled on the strongest competitor’s concern pages: sound familiar, how it shows up, what we work toward, how I work, practical details, FAQ. It ranks for “anxiety therapy Ontario”. Every fact is from the original site."),
    page("depression-therapy",
         "Therapy for low mood and depression, online in Ontario",
         "Get your energy back, enjoy things again, and feel like yourself.",
         "Everything takes more effort than it should. You’re tired even after sleeping, texts go unanswered, and the things you used to love feel flat. Other people might not notice. You do.",
         [("In your thoughts", "Thinking nothing will change, and being hard on yourself."),
          ("In your body", "Tired all the time, sleeping too much or too little."),
          ("In what you do", "Pulling away from people and skipping things you used to enjoy."),
          ("In your day", "Hard to get going and keep up with work, school or home.")],
         ["Get through the day with more energy", "Enjoy time with people again",
          "Build a routine that holds you up", "Be kinder to yourself"],
         [("Do I need a diagnosis of depression?", "No. You don’t need a diagnosis to start. If you feel low and stuck, that’s enough to book the free call."),
          NO_MEDS,
          ("What if I’m in crisis?", "This isn’t a crisis service. If you’re in danger, call 911 or go to the nearest emergency department. Call or text 988 for suicide crisis support.")],
         "Therapy for Low Mood and Depression in Ontario | The Therapy Effect",
         "Get your energy back and enjoy things again. Online therapy for low mood and depression anywhere in Ontario. Free 15-minute call.",
         V2 + ": a page for low mood, written in the words people use (“tired all the time”) rather than the label. Includes crisis lines, because this page can reach people in a hard place."),
    page("burnout-therapy",
         "Burnout and stress therapy online in Ontario",
         "Stop running on empty, and get your sleep, energy and patience back.",
         "You keep going because you have to: work, school, family, caregiving, bills. By the end of the day there’s nothing left, and you snap at the people you love. Rest doesn’t fix it anymore.",
         [("In your thoughts", "Dreading tomorrow before today is over."),
          ("In your body", "Exhausted, tense, headaches, poor sleep."),
          ("In what you do", "A short temper, pulling away, everything feels like a chore."),
          ("In your day", "Falling behind at work or school, with no time for yourself.")],
         ["Have energy left at the end of the day", "Set limits without the guilt",
          "Sleep better and think clearly", "Feel like yourself at home again"],
         [("Can you help with my job situation?", "I don’t give career, financial or legal advice. Therapy helps with the stress and how it’s affecting you, so you can think clearly about what’s next."),
          ("Can I book evenings or weekends?", "Yes. Appointments are 7 days a week, 8 a.m. to 10 p.m. ET, subject to availability."),
          ("Will my benefits cover it?", "Your work benefits may cover it, depending on your plan. Tell me your insurer when you book, and I’ll check.")],
         "Burnout and Stress Therapy Online in Ontario | The Therapy Effect",
         "Stop running on empty. Online therapy for burnout and stress anywhere in Ontario, evenings and weekends. Free 15-minute call.",
         V2 + ": a page for burnout and stress, the problem working professionals (the main avatar) bring most. Evenings, weekends and benefits are answered on the page."),
]
