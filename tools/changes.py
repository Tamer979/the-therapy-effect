"""Every edit to the site, in order. apply_changes.py applies these to a fresh copy and builds /changes.html.

Text change:  {"page", "find" (a whole visible text line, as on the live site), "new", "why"}
HTML change:  {"page", "html_find" (exact HTML), "html_new", "why", "label"}; "{chg}" in html_new marks what to highlight.
page "*" = every page.
"""
import json

OUTCOME = "Outcome, not process"
CITIES = "Ontario cities and regions"

NEW_FAQ = [
    ("Do you see clients in Toronto, Mississauga, Hamilton or Ottawa?", "Yes. Sessions are online, so I see clients anywhere in Ontario, including Toronto, Mississauga, Brampton, Hamilton, Kitchener-Waterloo, London, Ottawa and smaller towns. You just need to be in Ontario during the session."),
    ("What if we’re not a good fit?", "That’s what the free 15-minute call is for. If it’s not right, there’s no cost and no obligation. And you can stop therapy any time."),
    ("What if I don’t know what to say?", "That’s okay. Start with what’s happening in your life and what you want to be different. There’s no script."),
    ("Can therapy be free for newcomers and refugees?", "It can cost you nothing out of pocket if you have IFHP coverage, which is mostly for refugee claimants and refugees. IFHP pays 70%, and I don’t collect the other 30%. You need a referral from a doctor or nurse practitioner, and IFHP has to approve the sessions. See the IFHP page for the full list."),
    ("Is therapy covered by OHIP?", "No. But your work benefits may cover it, depending on your plan, and people with IFHP coverage can get therapy with no out-of-pocket cost. Tell me your insurer when you book, and I will check."),
    ("What is the difference between a psychiatrist and a therapist?", "A psychiatrist is a medical doctor who diagnoses and prescribes medication, often in short appointments. A therapist like me offers real talk therapy: regular 45-minute sessions with the same person, focused on what you want to change. I don’t prescribe medication or give formal diagnoses. If you need either, your family doctor can help, and therapy can work alongside it."),
    ("Can I have an interpreter from outside my community?", "Yes. If privacy in your community worries you, ask for an interpreter from outside it. Interpreters work under confidentiality, and you never have to share more than you want."),
    ("Can I start without a doctor’s referral?", "Yes. Book the free call yourself. You don’t need a referral or a diagnosis. The one exception is IFHP, which asks for a letter from a doctor or nurse practitioner."),
    ("Is a Registered Social Worker a real therapist?", "Yes. Registered Social Workers in Ontario are regulated by their College and allowed to provide psychotherapy. Many workplace benefit plans cover RSW therapy. Check your own policy."),
    ("Does online therapy work as well as in person?", "Research shows video therapy can work about as well as in person for many concerns, like anxiety and low mood. You also skip the commute and the waiting room, which makes it easier to keep going."),
]
FAQ_ANCHOR = '<details class="group px-5 py-4"><summary class="cursor-pointer list-none font-semibold text-forest marker:content-none [&amp;::-webkit-details-marker]:hidden"><span class="flex items-start justify-between gap-4">Do you offer in-person appointments?'
FAQ_HTML = '<details class="group px-5 py-4" {chg}><summary class="cursor-pointer list-none font-semibold text-forest marker:content-none [&amp;::-webkit-details-marker]:hidden"><span class="flex items-start justify-between gap-4">%s<span aria-hidden="true" class="text-rust group-open:rotate-45">+</span></span></summary><p class="mt-3 text-ink-soft">%s</p></details>'
NEWCOMER = "Newcomer front door"
VOICE = "Voice guide"

CHANGES = [
    # ---------------------------------------------------------------- LAYOUT (structural; runs first)
    {"page": "index", "label": "Hero trimmed to promise + button (balances left and right)",
     "html_find": '<p class="mt-4 max-w-xl text-base text-ink-soft">Life can bring challenges that feel difficult to navigate alone. Whether you are experiencing anxiety, depression, stress, relationship difficulties, life transitions, or simply looking to better understand yourself, therapy can offer an opportunity to pause, reflect and move forward.</p><p class="mt-4 max-w-xl text-ink-soft">At The Therapy Effect, Omer Berih, MSW, RSW, a Registered Social Worker and psychotherapist, offers virtual psychotherapy and online counselling across Ontario for adults, children and youth. People come for support with anxiety, trauma, depression, self-esteem, emotional regulation, relationships, burnout and life transitions. Care is accessible and culturally responsive, and interpreter support can be arranged before you book.</p><p class="mt-6 rounded-card bg-cream-deep px-5 py-4 font-display text-xl text-forest">You don&#x27;t need to have everything figured out to begin.</p>', "html_new": "",
     "why": "Design: the left column held ~150 words while the image floated on the right. The hero is now headline, how-line and button beside the image."},
    {"page": "index", "label": "Intro paragraphs moved under the hero, side by side",
     "html_find": "</figure></div></section>",
     "html_new": '</figure></div></section><section class="bg-paper" id="intro"><div class="container-page grid gap-10 py-10 md:grid-cols-2 md:py-14" {chg}>' + '<p class="text-lg text-base text-ink-soft">Life can bring challenges that feel difficult to navigate alone. Whether you are experiencing anxiety, depression, stress, relationship difficulties, life transitions, or simply looking to better understand yourself, therapy can offer an opportunity to pause, reflect and move forward.</p>' + '<p class="text-lg text-ink-soft">At The Therapy Effect, Omer Berih, MSW, RSW, a Registered Social Worker and psychotherapist, offers virtual psychotherapy and online counselling across Ontario for adults, children and youth. People come for support with anxiety, trauma, depression, self-esteem, emotional regulation, relationships, burnout and life transitions. Care is accessible and culturally responsive, and interpreter support can be arranged before you book.</p>' + '</div></section>',
     "why": "Design: same two paragraphs, now in two balanced columns right under the hero instead of stacked in it. The trust strip follows."},
    {"page": "index", "label": "“You don’t need to have everything figured out to begin” is now the final booking headline",
     "html_find": '<p class="font-display text-2xl">Your healing journey is yours. We are here to support it.</p>',
     "html_new": '<div {chg}><p class="font-display text-2xl">You don’t need to have everything figured out to begin.</p><p class="mt-2 text-cream/90">Your healing journey is yours. We are here to support it.</p></div>',
     "why": "Funnel: reassurance at the last decision point, right beside the button. The privacy line sits under it."},
    # ---------------------------------------------------------------- DESIGN REVIEW (structural; runs first)
    {"page": "index", "label": "Newcomer heading same size as other section headings",
     "html_find": '<h2 class="font-display text-3xl text-forest">Need an interpreter?</h2>',
     "html_new": '<h2 class="font-display text-3xl text-forest md:text-4xl">Need an interpreter?</h2>',
     "why": "Design review: this is the second front door, but its heading was smaller (30px) than the others (36px)."},
    {"page": "*", "label": "Design fixes stylesheet",
     "html_find": "</head>", "html_new": '<link rel="stylesheet" href="/site.css"/></head>',
     "why": "Design review: hides the sticky booking bar on desktop (the header already has the button) and makes phone menu links 44px tall so they’re easy to tap."},
    {"page": "*", "label": "One name for the booking button: “Book your free 15-minute call”",
     "html_find": ">Book a free 15-minute consultation</a>", "html_new": ">Book your free 15-minute call</a>",
     "why": "Design review: the same button had 4 different labels. One action, one name. “Call” is friendlier than “consultation” and says it’s free and short."},
    {"page": "index", "label": "Bottom booking button renamed to match",
     "html_find": ">Book your free consultation</a>", "html_new": ">Book your free 15-minute call</a>",
     "why": "Design review: same button, same name everywhere."},
    # ---------------------------------------------------------------- HOME
    {"page": "index", "find": "Virtual Psychotherapy in Ontario for Adults, Children and Youth",
     "new": "Feel like yourself again. Sleep better, worry less, and stop carrying it alone.",
     "why": OUTCOME + ": the headline is the result. The search phrase moves to the label above it and the line below it."},
    {"page": "index", "label": "Label above the headline",
     "html_find": '<p class="text-xs font-semibold tracking-[0.18em] text-rust uppercase">The Therapy Effect</p>',
     "html_new": '<p class="text-xs font-semibold tracking-[0.18em] text-rust uppercase" {chg}>Online therapy in Ontario</p>',
     "why": "Keeps the search phrase at the top of the page, so the headline can be pure outcome."},
    {"page": "index", "find": "Your healing journey starts here.",
     "new": "Real talk therapy by video, anywhere in Ontario. Evenings and weekends, with someone who gets where you’re coming from.",
     "why": "Funnel order: outcome first (headline), then how it works (this line)."},
    {"page": "index", "label": "Booking button moved up, under the promise",
     "html_find": '<p class="mt-5 max-w-xl text-base text-ink-soft">Compassionate support. Meaningful conversations. A space for growth.</p>',
     "html_new": '<div class="mt-6 flex flex-wrap gap-3" {chg}><a class="btn btn-accent" href="https://thetherapyeffect.janeapp.com/">Book your free 15-minute call</a>'
                 '<a class="btn btn-ghost" href="/services">Explore our services</a></div><p class="mt-3 text-sm text-muted">No referral or diagnosis needed.</p>',
     "why": "Funnel order: promise → how → button. Before, the button sat under ~100 words. The button now carries the risk reversal (“free 15-minute call”), and on a phone it’s on the first screen."},
    {"page": "index", "label": "Old button row removed (moved up)",
     "html_find": '<div class="mt-6 flex flex-wrap gap-3"><a class="btn btn-accent" href="https://thetherapyeffect.janeapp.com/">Book a free consultation</a><a class="btn btn-ghost" href="/services">Explore our services</a></div>',
     "html_new": "",
     "why": "Same buttons, now higher up. No duplicate."},
    {"page": "index", "find": "Life can bring challenges that feel difficult to navigate alone. Whether you are experiencing anxiety, depression, stress, relationship difficulties, life transitions, or simply looking to better understand yourself, therapy can offer an opportunity to pause, reflect and move forward.",
     "new": "Life can feel hard to handle alone. Whether you can’t switch off at night, feel tired all the time, keep fighting with people you love, face a big change, or just want to understand yourself better, therapy gives you space to pause and move forward.",
     "why": "Keeps the original structure you liked, but swaps labels (anxiety, depression, stress) for what people actually feel. Many people won’t call themselves depressed, but they know they’re tired all the time."},
    {"page": "index", "find": "At The Therapy Effect, Omer Berih, MSW, RSW, a Registered Social Worker and psychotherapist, offers virtual psychotherapy and online counselling across Ontario for adults, children and youth. People come for support with anxiety, trauma, depression, self-esteem, emotional regulation, relationships, burnout and life transitions. Care is accessible and culturally responsive, and interpreter support can be arranged before you book.",
     "new": "I’m Omer Berih, MSW, RSW, a Registered Social Worker and psychotherapist. I see adults, children and youth by video anywhere in Ontario, from Toronto, Mississauga and Brampton to Hamilton, Ottawa and London. People come to me to calm anxiety, lift low mood, recover from burnout, rebuild confidence and get through big life changes. Interpreters can be arranged, and your work benefits may cover it.",
     "why": OUTCOME + " + " + CITIES + ": names the cities people search from and says what changes, not how."},
    {"page": "index", "label": "New trust strip under the hero",
     "html_find": '<section class="bg-cream"><div class="container-page grid gap-10 py-10 md:grid-cols-2 md:py-14">',
     "html_new": '<section class="bg-cream" {chg}><div class="container-page py-8"><ul class="flex flex-wrap gap-2">' + "".join(
         '<li class="inline-block rounded-full border border-line bg-paper px-4 py-2 text-sm text-ink">%s</li>' % t for t in [
             "Registered Social Worker · OCSWSSW #862474", "Direct billing: Sun Life, Medavie Blue Cross", "IFHP accepted",
             "Interpreters in 8+ languages", "7 days a week, 8 a.m. to 10 p.m.", "Online anywhere in Ontario"]) +
         '</ul></div></section><section class="bg-cream"><div class="container-page grid gap-10 py-10 md:grid-cols-2 md:py-14">',
     "why": VOICE + ": proof points right under the headline. Competitors put trust badges near the top, and these six are things most of them can’t claim."},
    {"page": "index", "label": "“What changes when therapy is working” removed", "section_with": "Client-centred and collaborative", "html_new": "",
     "why": "Omer’s own “Therapy that meets you where you are” section is here instead."},
    {"page": "index", "find": "These are concerns that may be supported within professional scope. Fit is discussed in an initial conversation, not assumed.",
     "new": "Find what sounds like you. In the free 15-minute call we’ll figure out together whether I’m the right fit.",
     "why": "Plain language. “Within professional scope” reads like a disclaimer, not an invitation."},
    {"page": "index", "find": "Emotional expression, self-esteem, anxiety and difficult experiences.", "new": "Kids and teens who open up, handle big feelings and feel confident at school again.", "why": OUTCOME},
    {"page": "index", "find": "Anxiety, depression, burnout, relationships and life changes.", "new": "Get your energy, focus and relationships back when life has been too much.", "why": OUTCOME},
    {"page": "index", "find": "Worry, uncertainty and the way stress shows up day to day.", "new": "Quiet the racing thoughts, ride out panic and do the things worry has been stopping you from doing.", "why": OUTCOME},
    {"page": "index", "find": "Low mood, low motivation and emotional exhaustion.", "new": "Get your energy back, enjoy things again and rebuild a routine that works.", "why": OUTCOME},
    {"page": "index", "find": "Difficult experiences, at a pace that respects safety and choice.", "new": "Make sense of what happened and feel steadier day to day, always at your pace.", "why": OUTCOME},
    {"page": "index", "find": "Confidence, self-worth and how you see yourself.", "new": "Quiet the inner critic, stop people-pleasing and back yourself.", "why": OUTCOME},
    {"page": "index", "find": "School pressure, performance worries and the strain of keeping up.", "new": "Study without the dread, walk into exams clearer, and stop measuring your worth by your grades.", "why": OUTCOME},
    {"page": "index", "find": "Culturally responsive care that can include racism, culture and identity.", "new": "Be understood the first time, by a therapist who gets racism, faith, culture and family expectations.", "why": OUTCOME + ": 60% of Black Canadians say a provider who shares their background would make them more likely to seek help."},
    {"page": "index", "find": "Psychotherapy for youth involved with the justice system. Legal advice is not provided.", "new": "Help young people involved with the justice system handle the stress, rebuild trust at home and move forward.", "why": OUTCOME + ": the legal-advice disclaimer stays on the Services page."},
    {"page": "index", "find": "Emotional wellness, self-advocacy and navigating systems.", "new": "Speak up for what you need and navigate systems with less stress and more confidence.", "why": OUTCOME},
    {"page": "index", "find": "Cultural adjustment, isolation and unfamiliar systems.", "new": "Feel less alone, more settled and more like yourself in a new country.", "why": OUTCOME},
    {"page": "index", "find": "The Interim Federal Health Program is accepted. Psychotherapy for covered clients is a specialized service.", "new": "Refugee claimants and protected persons with IFHP coverage can get therapy through the program.", "why": "Says who this is for, in the words they’d use."},
    {"page": "index", "find": "Accessible support on your schedule", "new": "Therapy that fits around your life", "why": OUTCOME},
    {"page": "index", "find": "Virtual psychotherapy throughout Ontario", "new": "From home anywhere in Ontario, with no commute and no waiting room", "why": OUTCOME},
    {"page": "index", "find": "Complimentary 15-minute consultation", "new": "A free 15-minute call to see if we’re a fit", "why": "Plain language: “complimentary consultation” → “free call”."},
    {"page": "index", "find": "Appointments seven days a week, 8:00 a.m. to 10:00 p.m. Eastern Time, subject to availability", "new": "Evenings and weekends: 7 days a week, 8 a.m. to 10 p.m. ET (subject to availability)", "why": "Leads with “evenings and weekends”, the avatar’s real need when working 9 to 5."},
    {"page": "index", "find": "Need an interpreter?", "new": "Therapy in your language, with no out-of-pocket cost if you have IFHP", "why": NEWCOMER + ": no competitor (0 of 38) offers interpreters or mentions IFHP. This is the open space, so it gets its own headline."},
    {"page": "index", "find": "Interpreter-supported psychotherapy can be requested for virtual counselling in Ontario. Languages that may be arranged include Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa and Yoruba. Other language interpreters may also be available. Send an inquiry and name the language before you book. The interpreter fee is $24.99 for each paid appointment where an interpreter is confirmed. It is listed separately from the therapy fee. Availability is not guaranteed, and the free consultation stays $0.",
     "new": "Say what you really mean in the language you think and feel in. Interpreters can be arranged in Arabic, Farsi, Tigrinya, Amharic, Hindi, Punjabi, Hausa, Yoruba and more, and you can ask for one from outside your community. <strong>Interpreters are for the initial assessment and ongoing sessions only.</strong> If you have IFHP (Interim Federal Health Program) coverage, the program pays 70% and I don’t collect the rest. You need a referral from a doctor or nurse practitioner. Without IFHP, the interpreter fee is $24.99 per paid session.",
     "why": OUTCOME + ": about half as long, with the same facts."},
    {"page": "index", "find": "Sun Life, Medavie Blue Cross, TELUS eClaims", "new": "Use your workplace benefits", "why": "The heading now says the benefit. Insurer names move into the sentence below."},
    {"page": "index", "find": "Receipts are provided for reimbursement. Please inquire about direct billing when booking. The Therapy Effect accepts the Interim Federal Health Program (IFHP) and provides specialized psychotherapy for clients covered by the program.",
     "new": "So money is one less worry. Sun Life, Medavie Blue Cross and TELUS eClaims plans may cover it, depending on your plan. Tell me your insurer when you book, and I’ll check. You can ask for direct billing, or get a receipt to send in. IFHP is accepted too.",
     "why": "Cost is the #1 barrier (46% in national surveys). This answers it first."},
    {"page": "index", "find": "A complimentary 15-minute conversation to ask questions and explore whether services may be a good fit.", "new": "In 15 free minutes, get your questions answered and know if this is right for you.", "why": OUTCOME + ": what you leave the call with."},
    {"page": "index", "find": "Complete your initial assessment", "new": "Get a clear plan", "why": OUTCOME + ": the step’s name is now its result."},
    {"page": "index", "find": "Explore your concerns, experiences, strengths and goals during a 60-minute appointment ($199.99).", "new": "In 60 minutes ($199.99) we map out what’s going on and what you want to change, so you know where we’re headed.", "why": OUTCOME},
    {"page": "index", "find": "Begin your therapy journey", "new": "Start feeling the difference", "why": OUTCOME},
    {"page": "index", "find": "Work collaboratively toward your goals in individualized 45-minute sessions ($119.99).", "new": "45 focused minutes ($119.99) of real talk therapy, with the same therapist every time and skills you use between appointments.", "why": OUTCOME},
    {"page": "index", "find": "Your healing journey is yours. We are here to support it.", "new": "Say the things you’ve always wanted to say, knowing they stay between us.", "why": "Privacy as a benefit, right next to the booking button, without legal wording."},
    {"page": "index", "label": "New section: Virtual therapy anywhere in Ontario",
     "html_find": '<section class="bg-cream"><div class="container-page py-10 md:py-12"><h2 class="font-display text-3xl text-forest">Find us</h2>',
     "html_new": '<section class="bg-paper" {chg}><div class="container-page py-10 md:py-14"><h2 class="font-display text-3xl text-forest md:text-4xl">Virtual therapy anywhere in Ontario</h2>'
                 '<p class="mt-4 max-w-3xl text-ink-soft">Every session is online, so it doesn’t matter where in Ontario you live. I work with clients right across the province, including:</p>'
                 '<div class="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">'
                 '<div class="rounded-card border border-line bg-cream p-6"><h3 class="font-display text-2xl text-forest">Toronto and the GTA</h3><p class="mt-3 text-ink-soft">Toronto, Scarborough, North York, Etobicoke, Mississauga, Brampton, Vaughan, Markham, Richmond Hill, Oakville, Milton, Pickering, Ajax, Whitby and Oshawa</p></div>'
                 '<div class="rounded-card border border-line bg-cream p-6"><h3 class="font-display text-2xl text-forest">Hamilton and the Golden Horseshoe</h3><p class="mt-3 text-ink-soft">Hamilton, Burlington, St. Catharines, Niagara Falls, Welland and Grimsby</p></div>'
                 '<div class="rounded-card border border-line bg-cream p-6"><h3 class="font-display text-2xl text-forest">Southwestern Ontario</h3><p class="mt-3 text-ink-soft">Kitchener, Waterloo, Cambridge, Guelph, London, Windsor, Brantford and Sarnia</p></div>'
                 '<div class="rounded-card border border-line bg-cream p-6"><h3 class="font-display text-2xl text-forest">Eastern Ontario</h3><p class="mt-3 text-ink-soft">Ottawa, Kingston, Belleville, Peterborough and Cornwall</p></div>'
                 '<div class="rounded-card border border-line bg-cream p-6"><h3 class="font-display text-2xl text-forest">Central and Northern Ontario</h3><p class="mt-3 text-ink-soft">Barrie, Orillia, Sudbury, North Bay, Sault Ste. Marie and Thunder Bay</p></div>'
                 '<div class="rounded-card border border-line bg-forest p-6 text-cream"><h3 class="font-display text-2xl">Not on the list?</h3><p class="mt-3 text-cream/90">If you’re in Ontario during your session, you can book. Small towns and rural areas included.</p></div>'
                 '</div></div></section>'
                 '<section class="bg-cream"><div class="container-page py-10 md:py-12"><h2 class="font-display text-3xl text-forest">Find us</h2>',
     "why": CITIES + ": people search “therapist Mississauga” or “online therapy Hamilton”. These names were nowhere on the site. Grouping by region reads naturally and doesn’t look like keyword stuffing."},
    {"page": "index", "label": "Search description (Google snippet)",
     "html_find": 'content="Virtual psychotherapy across Ontario for adults, children and youth. Omer Berih, MSW, RSW offers compassionate, accessible and culturally responsive support."',
     "html_new": 'content="Feel like yourself again. Virtual therapy for adults, youth and children anywhere in Ontario, including Toronto, Mississauga, Brampton, Hamilton and Ottawa. Free 15-minute call."',
     "why": CITIES + " + " + OUTCOME + ": this is the text Google shows under the link."},
    {"page": "*", "label": "Structured data: areas served (every page)",
     "html_find": '"areaServed":{"@type":"AdministrativeArea","name":"Ontario, Canada"}',
     "html_new": '"areaServed":[{"@type":"AdministrativeArea","name":"Ontario, Canada"},' + ",".join(
         '{"@type":"City","name":"%s"}' % c for c in ["Toronto", "Mississauga", "Brampton", "Vaughan", "Markham", "Oakville", "Hamilton", "Burlington", "Kitchener", "Waterloo", "Guelph", "London", "Windsor", "Ottawa", "Kingston", "Barrie", "St. Catharines", "Oshawa", "Sudbury", "Thunder Bay"]) + "]",
     "why": CITIES + ": tells Google and AI assistants which cities the practice serves. Visitors don’t see it."},

    # ---------------------------------------------------------------- FOOTER (every page)
    {"page": "*", "find": "Virtual psychotherapy for children, youth and adults across Ontario.",
     "new": "Online therapy for children, youth and adults anywhere in Ontario, from Toronto and the GTA to Hamilton, Ottawa, London and Sudbury.",
     "why": CITIES + ": the footer is on every page, so every page now names the main cities."},
    {"page": "*", "find": "Virtual psychotherapy for clients located in Ontario, Canada.",
     "new": "Online, anywhere in Ontario: Toronto, Mississauga, Brampton, Hamilton, Kitchener-Waterloo, Ottawa and beyond.",
     "why": CITIES},

    # ---------------------------------------------------------------- SERVICES
    {"page": "services", "find": "Virtual psychotherapy and online counselling in Ontario for adults, children and youth, with Omer Berih, MSW, RSW. Services include anxiety, depression, academic stress, BIPOC communities, youth in conflict with the law, and settlement support.",
     "new": "Online therapy anywhere in Ontario for adults, children and youth, with Omer Berih, MSW, RSW. Find what sounds like you below, and see what can change.",
     "why": OUTCOME},
    {"page": "services", "find": "Child and youth psychotherapy addresses anxiety, emotional regulation, school-related stress, peer relationships, family change, and self-esteem. Sessions provide a structured setting in which children and adolescents can describe their concerns and develop practical ways of coping. Caregiver involvement is determined by the young person’s age, capacity, consent, and confidentiality. Services are provided virtually across Ontario.",
     "new": "When your child or teen is anxious, angry, withdrawn or struggling at school, therapy helps them cope in ways that work for them. The goal is calmer days at home, fewer blow-ups, and a young person who feels confident enough to talk to you again. Caregivers are involved in a way that fits the young person’s age and consent. Sessions are online, anywhere in Ontario.",
     "why": OUTCOME + ": written for the worried parent (secondary avatar)."},
    {"page": "services", "find": "Adult psychotherapy addresses persistent worry, low mood, burnout, relationship difficulties, grief, questions of identity, and periods of significant life change. Sessions examine current concerns, existing strengths, and the goals the client wishes to pursue. The work is individual, collaborative, and provided virtually for adults located in Ontario.",
     "new": "For worry that won’t switch off, low mood, burnout, relationship strain, grief or a big life change. Together we find what’s keeping you stuck, so you can get your energy, focus and relationships back. Individual sessions, online, for adults anywhere in Ontario.",
     "why": OUTCOME},
    {"page": "services", "find": "Anxiety therapy addresses excessive worry, panic, rumination, and the physical symptoms that accompany a heightened stress response. Sessions identify the situations and thoughts that maintain anxiety and develop strategies for managing it in daily life. The aim is greater stability and functioning. A specific outcome is not guaranteed.",
     "new": "Anxiety therapy helps you quiet racing thoughts, ride out panic and stop avoiding the things that matter. We find what sets your anxiety off and practise ways to handle it, so you can sleep, work and see people without worry in charge. Everyone’s progress is different.",
     "why": OUTCOME + ": “A specific outcome is not guaranteed” becomes the softer “Everyone’s progress is different”."},
    {"page": "services", "find": "Depression support addresses low mood, reduced motivation, emotional exhaustion, loss of interest, and withdrawal from usual activities. Sessions explore the factors contributing to these difficulties and support a return to routine, relationships, and self-care. Progress is individual, and no timeline for improvement is promised.",
     "new": "When everything feels heavy, getting out of bed, replying to texts or enjoying anything can feel impossible. Depression support helps you understand what’s draining you and rebuild step by step: routine, energy, connection and the things you used to love. Progress looks different for everyone, and we go at your pace.",
     "why": OUTCOME},
    {"page": "services", "find": "Trauma therapy addresses the effects of frightening, painful, or overwhelming experiences, including hypervigilance, emotional numbing, shame, sleep disturbance, and coping patterns that developed afterward. The work proceeds at the client’s pace, with safety and choice kept central. No particular technique is imposed, and resolution of past events is not guaranteed.",
     "new": "After something frightening or overwhelming, you might feel on edge, numb, ashamed or unable to sleep. Therapy helps you feel safer, steadier and more in control of your day, without being pushed to relive anything. You set the pace, and nothing is forced on you.",
     "why": OUTCOME},
    {"page": "services", "find": "This service addresses self-criticism, people-pleasing, comparison, and beliefs that undermine confidence in work and relationships. Sessions examine how those patterns developed and support clearer boundaries, a more accurate self-assessment, and decisions that reflect the client’s values.",
     "new": "Quiet the inner critic, stop people-pleasing and stop comparing yourself to everyone else. We look at where those patterns came from, so you can set clear boundaries, see yourself more fairly and live by what you value.",
     "why": OUTCOME},
    {"page": "services", "find": "Academic stress counselling addresses performance pressure, difficulty keeping up with coursework, examination anxiety, perfectionism, and the effect of school demands on sleep, mood, and relationships. Sessions consider both the academic load and the personal impact of that pressure. Services are provided virtually across Ontario.",
     "new": "For students drowning in deadlines, dreading exams or tying their worth to their grades. Therapy helps you handle the pressure, study with a clearer head and protect your sleep and mood. Online, anywhere in Ontario.",
     "why": OUTCOME},
    {"page": "services", "find": "The practice specializes in culturally responsive psychotherapy for Black, Indigenous, and People of Colour. Sessions can address racial stress, discrimination, belonging, faith, family expectations, and the strengths clients already use. Culture and identity are treated as relevant to mental health. Clients are not asked to set those experiences aside, and no person is reduced to a single aspect of identity.",
     "new": "Culturally responsive therapy for Black, Indigenous and People of Colour, so you’re understood the first time. Bring racial stress, discrimination, belonging, faith or family expectations, or none of it. Your culture and identity are welcome here, and you’re never reduced to one part of who you are.",
     "why": OUTCOME},
    {"page": "services", "find": "This service provides psychotherapy for youth who are in conflict with the law, including distress related to charges, court involvement, school exclusion, family conflict, and the shame that may follow. The focus is emotional well-being and support. Legal advice, court advocacy, and mandated programs are not provided. Caregiver involvement depends on age, consent, and privacy.",
     "new": "For young people in conflict with the law who are dealing with charges, court, school exclusion, family conflict or shame. Therapy helps them cope with the stress, rebuild trust at home and think clearly about what comes next. Legal advice, court advocacy and mandated programs aren’t provided. Caregiver involvement depends on age, consent and privacy.",
     "why": OUTCOME + ": the required disclaimers stay."},
    {"page": "services", "find": "This service draws on professional experience supporting people with developmental disabilities, mental health concerns, and complex needs. Psychotherapy may address accessibility-related stress, self-advocacy, identity, relationships, and transitions. Communication and pacing are adapted to the client’s needs. Services are provided virtually across Ontario.",
     "new": "Built on years of supporting people with developmental disabilities, mental health concerns and complex needs. Therapy can help you handle the stress of barriers, speak up for what you need and feel more confident. Communication and pacing are adapted to you.",
     "why": OUTCOME},
    {"page": "services", "find": "Settlement-focused psychotherapy addresses family separation, loss of familiar roles, employment or school transition, isolation, and the identity questions that can accompany relocation. Culture, language, and lived experience are included as part of the clinical conversation. Immigration advice and legal services are not provided. Interpreter support may be requested before booking.",
     "new": "Moving to Canada can mean family far away, a career on hold, isolation and questions about who you are now. Therapy helps you feel less alone, more settled and more like yourself in a new place. Your culture and language are part of the conversation, and an interpreter can be requested before booking. Immigration and legal advice aren’t provided.",
     "why": OUTCOME + ": written for the newcomer avatar."},
    {"page": "services", "find": "The Therapy Effect accepts the Interim Federal Health Program (IFHP). Psychotherapy for clients covered by IFHP is a specialized area of this practice. Clients are asked to identify IFHP coverage at the time of booking so the appointment can be arranged under the program.",
     "new": "Covered by the Interim Federal Health Program (IFHP)? You can get therapy through the program here, and supporting IFHP clients is a specialized part of this practice. Just mention your IFHP coverage when you book so the appointment is set up correctly.",
     "why": "Plain language, addressed to the person directly."},

    # ---------------------------------------------------------------- FEES
    {"page": "fees", "find": "Current virtual therapy costs are listed so you can decide before you begin. These fees are for Registered Social Worker psychotherapy. Ask about direct billing when you book. Insurance coverage for psychotherapy depends on your policy and is never guaranteed.",
     "new": "No surprises: every price is right here. Your work benefits may cover it, depending on your plan. Tell me your insurer when you book, and I’ll check. If you have IFHP coverage, there is no out-of-pocket cost. <a class=\"font-semibold text-forest underline-offset-4 hover:underline\" href=\"/services/ifhp\">See if you qualify</a>",
     "why": OUTCOME + ": cost is the #1 reason people don’t start, so this leads with reassurance."},
    # ---------------------------------------------------------------- WHAT TO EXPECT
    {"page": "expect", "find": "Beginning virtual psychotherapy in Ontario can feel unfamiliar. The process is meant to be welcoming, clear and collaborative. You do not need a formal diagnosis to inquire or begin.",
     "new": "Starting therapy can feel like a big step. Here’s exactly what happens, so you know what you’re getting before you commit. You don’t need a diagnosis to start.",
     "why": "Answers “I don’t know where to start”, the avatar’s first headache."},
    {"page": "expect", "find": "A 60-minute appointment ($199.99) to explore what brought you to therapy, current concerns, relevant experiences, strengths, supports and what you would like to work toward. You do not need to share everything immediately.",
     "new": "In 60 minutes ($199.99) we talk through what brought you here and what you want to be different. You don’t have to share everything at once. You leave with a clear starting point.",
     "why": OUTCOME},
    {"page": "expect", "find": "Goals are identified together. They can be meaningful and realistic, and they may change as circumstances change.",
     "new": "We set goals you actually care about, like sleeping through the night, handling conflict or feeling confident at work. They can change as your life does.",
     "why": OUTCOME + ": concrete examples of goals."},
    {"page": "expect", "find": "Sessions are 45 minutes ($119.99). You are encouraged to ask questions, give feedback and say what is or is not working.",
     "new": "45-minute sessions ($119.99) where you build skills, track progress and tell me honestly what is and isn’t working, so every session counts.",
     "why": OUTCOME},

    # ---------------------------------------------------------------- FAQ (new questions, visible + structured data from one list)
    {"page": "faq", "label": "New FAQs: locations, newcomers, OHIP, RSW, online therapy",
     "html_find": FAQ_ANCHOR,
     "html_new": "".join(FAQ_HTML % qa for qa in NEW_FAQ) + FAQ_ANCHOR,
     "why": CITIES + " + GEO: the exact questions people ask Google and ChatGPT, answered in a sentence or two. Includes the Reddit pain points (OHIP, psychiatrist vs therapist) and the newcomer front door."},
    {"page": "faq", "label": "FAQ structured data: the new questions",
     "html_find": '"mainEntity":[',
     "html_new": '"mainEntity":[' + "".join(json.dumps({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}, ensure_ascii=False) + "," for q, a in NEW_FAQ),
     "why": "The same questions, in the format Google and AI assistants read."},

    # ---------------------------------------------------------------- CONTACT
    {"page": "contact", "find": "You don’t have to navigate everything on your own. Whether you are ready to begin or simply have questions, you can explore the next step here.",
     "new": "The hardest part is reaching out, and you’re already here. Book a free 15-minute call to ask questions and see if we’re a fit. No pressure, no commitment.",
     "why": "Lowers the barrier to booking."},
    {"page": "contact", "find": "Ask questions and explore whether services may be a good fit. Not a clinical assessment.",
     "new": "Get your questions answered and know if this is right for you. Not a clinical assessment.", "why": OUTCOME},

    # ---------------------------------------------------------------- INTERPRETER
    {"page": "interpreter", "find": "I can arrange interpreter-supported psychotherapy when you are more comfortable in a language other than English. A request is confirmed only after availability, confidentiality and the full cost are agreed.",
     "new": "Say what you really mean, in the language you feel it in. I can arrange an interpreter for your sessions, so language never stands between you and feeling better. A request is confirmed only after availability, confidentiality and the full cost are agreed.",
     "why": OUTCOME},

    # ---------------------------------------------------------------- REFERRALS
    {"page": "referrals", "find": "I offer a straightforward pathway for organizations and professionals connecting people with virtual therapy Ontario — while respecting privacy, autonomy and the right to choose care.",
     "new": "Refer with confidence. Your clients, students or employees get online therapy anywhere in Ontario, with evening and weekend times, interpreter support and IFHP accepted. Every referral respects privacy, autonomy and the right to choose care.",
     "why": OUTCOME + ": what the referral partner gets. Also fixes the broken phrase “virtual therapy Ontario”."},

    # ---------------------------------------------------------------- START + LANDING PAGES
    {"page": "start", "find": "I am Omer Berih, MSW, RSW. I offer culturally responsive online counselling for adults, youth and children.",
     "new": "I’m Omer Berih, MSW, RSW. I help adults, youth and children across Ontario feel calmer, more confident and more like themselves.",
     "why": OUTCOME},
    {"page": "black-clients", "find": "I am Omer Berih, MSW, RSW, a Black Muslim Registered Social Worker and psychotherapist. I offer virtual therapy in Ontario for adults, youth and children, including Black and other racialized clients who want care that takes identity seriously.",
     "new": "I’m Omer Berih, MSW, RSW, a Black Muslim Registered Social Worker and psychotherapist. I help Black and racialized adults, youth and children across Ontario feel understood the first time, so your energy goes into feeling better, not explaining yourself.",
     "why": OUTCOME + ": this is the primary avatar’s page."},
    {"page": "black-clients", "find": "I work in a strengths-based, culturally responsive, anti-oppressive and trauma-informed way. That means I pay attention to the person in front of me, not a stereotype, and I do not treat race as the only thing about you. Some people come to talk about racial identity. Others come for anxiety, low mood, school stress, relationships or a difficult life experience, and identity is simply part of the context.",
     "new": "You get a therapist who sees you, not a stereotype, and who won’t treat race as the only thing about you. Some people come to work through racial identity. Others come for anxiety, low mood, school stress, relationships or a difficult life experience, and identity is simply part of the context.",
     "why": OUTCOME},
    {"page": "newcomers", "find": "I am Omer Berih, MSW, RSW. I offer virtual therapy in Ontario for newcomers, immigrants and people still finding their footing after a move. Settlement is practical, and it is also emotional.",
     "new": "I’m Omer Berih, MSW, RSW. I help newcomers across Ontario feel settled, less alone and more like themselves, in the language you feel things in. Settlement is practical, and it is also emotional.",
     "why": OUTCOME},
    {"page": "mens-therapy", "find": "I am Omer Berih, MSW, RSW. I offer virtual therapy in Ontario for men who want a direct conversation about what is weighing on them. You do not need the right words before you book.",
     "new": "I’m Omer Berih, MSW, RSW. I help men across Ontario get out of their heads, handle the pressure and show up better at work and at home. You don’t need the right words before you book.",
     "why": OUTCOME + ": half of Canadian men say they don’t like asking for help, so this is direct and practical."},
    {"page": "job-loss-stress", "find": "I am Omer Berih, MSW, RSW. I offer virtual therapy in Ontario when work, money or the pressure to keep going starts to affect your mood, sleep, relationships or sense of yourself.",
     "new": "I’m Omer Berih, MSW, RSW. When work or money stress is wrecking your sleep, mood or relationships, therapy helps you steady yourself and think clearly about what’s next.",
     "why": OUTCOME},

    # ---------------------------------------------------------------- BEFORE/AFTER BLOCKS (niche pages)
    {"page": 'mens-therapy', "label": "New: where you are now / where you can get to", "html_find": '<p>Men come to me with anxiety', "html_new": '<div class="grid gap-4 md:grid-cols-2" {chg}><div class="rounded-card border border-line bg-cream p-6"><h2 class="font-display text-2xl text-forest">Where you are now</h2><ul class="mt-3"><li class="mt-2">Holding it together for everyone else</li><li class="mt-2">Running on empty</li><li class="mt-2">Stress coming out as anger or no sleep</li></ul></div><div class="rounded-card border border-line bg-forest p-6 text-cream"><h2 class="font-display text-2xl">Where you can get to</h2><ul class="mt-3"><li class="mt-2">Calmer at home</li><li class="mt-2">Focused at work</li><li class="mt-2">Sleeping again</li><li class="mt-2">Talking to someone who gets you</li></ul></div></div>' + '<p>Men come to me with anxiety',
     "why": OUTCOME + ": names their situation in their words, then the result. Borrowed from the strongest competitor niche pages."},
    {"page": 'black-clients', "label": "New: where you are now / where you can get to", "html_find": '<p>Racism, discrimination and cultural barriers', "html_new": '<div class="grid gap-4 md:grid-cols-2" {chg}><div class="rounded-card border border-line bg-cream p-6"><h2 class="font-display text-2xl text-forest">Where you are now</h2><ul class="mt-3"><li class="mt-2">Tired of explaining yourself</li><li class="mt-2">Carrying racism, work stress or family pressure</li><li class="mt-2">Feeling like no one really gets it</li></ul></div><div class="rounded-card border border-line bg-forest p-6 text-cream"><h2 class="font-display text-2xl">Where you can get to</h2><ul class="mt-3"><li class="mt-2">Understood the first time</li><li class="mt-2">Lighter and more like yourself</li><li class="mt-2">Clear on what you want next</li></ul></div></div>' + '<p>Racism, discrimination and cultural barriers',
     "why": OUTCOME + ": names their situation in their words, then the result. Borrowed from the strongest competitor niche pages."},
    {"page": 'newcomers', "label": "New: where you are now / where you can get to", "html_find": '<p>A new country can bring isolation', "html_new": '<div class="grid gap-4 md:grid-cols-2" {chg}><div class="rounded-card border border-line bg-cream p-6"><h2 class="font-display text-2xl text-forest">Where you are now</h2><ul class="mt-3"><li class="mt-2">Far from family and feeling alone</li><li class="mt-2">Starting over at work or school</li><li class="mt-2">Not sure who you are here yet</li></ul></div><div class="rounded-card border border-line bg-forest p-6 text-cream"><h2 class="font-display text-2xl">Where you can get to</h2><ul class="mt-3"><li class="mt-2">Settled and less alone</li><li class="mt-2">Steady enough to build your new life</li><li class="mt-2">Talking in the language you feel things in</li></ul></div></div>' + '<p>A new country can bring isolation',
     "why": OUTCOME + ": names their situation in their words, then the result. Borrowed from the strongest competitor niche pages."},
    {"page": 'job-loss-stress', "label": "New: where you are now / where you can get to", "html_find": '<p>Job loss, a reduced income', "html_new": '<div class="grid gap-4 md:grid-cols-2" {chg}><div class="rounded-card border border-line bg-cream p-6"><h2 class="font-display text-2xl text-forest">Where you are now</h2><ul class="mt-3"><li class="mt-2">Lying awake about money</li><li class="mt-2">Feeling ashamed or stuck</li><li class="mt-2">Short with the people at home</li></ul></div><div class="rounded-card border border-line bg-forest p-6 text-cream"><h2 class="font-display text-2xl">Where you can get to</h2><ul class="mt-3"><li class="mt-2">Sleeping again</li><li class="mt-2">Thinking clearly about what’s next</li><li class="mt-2">Calmer with the people you love</li></ul></div></div>' + '<p>Job loss, a reduced income',
     "why": OUTCOME + ": names their situation in their words, then the result. Borrowed from the strongest competitor niche pages."},

    # ---------------------------------------------------------------- HEADER (runs after the button rename)
    {"page": "*", "label": "Header button moved down into the menu row",
     "html_find": '<div class="hidden items-center gap-2 lg:flex"><a class="btn btn-accent" href="https://thetherapyeffect.janeapp.com/">Book your free 15-minute call</a></div>',
     "html_new": "",
     "why": "Design: the button floated beside the logo, out of line with the menu. It now ends the menu row."},
    {"page": "*", "label": "Booking button at the end of the menu",
     "html_find": '">Contact</a></nav>',
     "html_new": '">Contact</a><a class="btn btn-accent nav-cta" href="https://thetherapyeffect.janeapp.com/">Book your free 15-minute call</a></nav>',
     "why": "Design: one row, lined up: menu links on the left, the booking button on the right. On phones it’s the last item in the open menu."},
]
