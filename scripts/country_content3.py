"""Third round of country-specific copy for the five pages that still shared the most text
(Bahrain, Kuwait, Oman, Qatar, Ireland). Used by country_unique3.py.
Facts only from the existing pages: fees, time zones, cities, payment methods, safeguarding rules.
No invented numbers, no em dashes. None = keep the current text."""

FT = '<a href="../free-trial/" class="in-link">2 free trial classes</a>'
FEESP = '<a href="../fees/" class="in-link">fees page</a>'
FEES = '<a href="../fees/" class="in-link">fees table for every course</a>'
WOMEN = '<a href="../online-quran-classes-for-women/" class="in-link">online Quran classes for women</a>'
FREE2 = '<a href="../free-trial/" class="in-link">2 free classes</a>'
FAQ = '<a href="../faq/" class="in-link">FAQ and safeguarding page</a>'
RAM = '<a href="../blogs/ramadan-quran-plan/" class="in-link" data-pub="2027-01-19" data-pub-mode="unwrap">Ramadan Quran plan</a>'

C = {}

C["qatar"] = {
    "hero": "Quran Online Tarteel runs online Quran classes in Qatar for children and women: one student, one female teacher and a fixed slot in Qatar time. Families in Doha, Al Rayyan, Al Wakrah, Lusail and Al Khor choose English, Urdu or Arabic for the explanations, and lessons go from the first Noorani Qaida letters to fluent reading, Tajweed and Hifz. The first 2 classes are free.",
    "cmp_intro": "A Quran centre in Doha and a lesson at home suit different families. This is where they differ for most parents:",
    "cmp_rows": [
        ("Teacher", "A woman teacher for every student", "Male or female, depending on the centre"),
        ("Travel", "Nothing to drive to, even in July", "A drive through Doha traffic, then a wait"),
        ("Attention", "Your child reads, the teacher listens", "Shared with the rest of the group"),
        ("Schedule", "A slot that fits your family's week", "Set by the centre's timetable"),
        ("Moving abroad", "Same teacher wherever you move next", "Find a new class and begin again"),
    ],
    "why_intro": "Parents in Qatar tend to ask the same three things: who the teacher is, who else can see the child, and whether lessons keep going through exams and summer travel. These rules hold for every class:",
    "why_card": ("One teacher, one slot, every week", "Your child sees the same teacher at the same time each week, so reading improves steadily instead of restarting after every break."),
    "why_try": f"Book {FT} first. If the teacher suits your child, pick a monthly plan in Qatari riyals on our {FEESP}.",
    "women_intro": "Many women in Qatar fit their lesson into the late morning, once the school run is done, or into the hour after Isha when the house is quiet. It is always one woman teaching one woman, in private.",
    "women_cards": [
        ("Never learned the letters?", "The Qaida starts from alif, so you can begin with nothing and move at a speed that suits you."),
        ("Polish, memorise, understand", f"Correct Tajweed habits, finish Juz Amma or read the meaning with Tafseer. Every course is on our {WOMEN} page."),
    ],
    "times_intro": "Doha runs on Arabia Standard Time (AST, UTC+3) all year, two hours behind Pakistan. The slots below sit inside our teachers' normal day:",
    "times_who": ["Mothers after the school drop-off", "Younger children back from school", "Kids after sport or tuition", "Working women and teenagers", "Weekend revision and Hifz students"],
    "times_note": "Qatar keeps the same clock all year, so a booked slot never shifts. When school hours get shorter in Ramadan, most families move the lesson to after Iftar.",
    "tips": [
        ("Weekend", "Friday and Saturday, so weekly lessons usually fall between Sunday and Thursday."),
        ("Summer", "Lessons carry on at home in Doha, or from Pakistan if you travel for the holidays."),
        ("Language", "Explanations in English, Urdu or Arabic, whichever your child follows best."),
        ("Payment", "Paid monthly in advance in QAR, starting after the 2 free classes."),
    ],
    "faq": [
        f"For Noorani Qaida, Quran reading (Nazra) and Tajweed, a month costs QAR 150 at 2 days a week, QAR 220 at 4 days a week, or QAR 220 on the weekend plan (Saturday and Sunday). Each class is 25–30 minutes. Nobody pays for the first 2 classes, and Hifz and Tafseer prices are in the {FEES}.",
        "Yes, anywhere in the country: Doha, Al Rayyan, Al Wakrah, Lusail, Al Khor, Umm Salal and the towns in between. The lesson happens on a phone, tablet or laptop at home, so all you need is a stable connection. The class link and time always go to a parent, never to the child.",
        f"Yes. A woman in Qatar can start from the very first letter, work on Tajweed, memorise surahs or study translation and Tafseer, always with a female teacher and never in a group. Mornings while children are at school are a popular choice. Adult men are not enrolled. Details are on our {WOMEN} page.",
        "Most bookings are after school, in the evening or at the weekend, and weekday mornings work too. All times are set in Arabia Standard Time (AST, UTC+3). Our teachers are in Pakistan, two hours ahead of Doha, so a 3:00 pm lesson in Qatar is 5:00 pm for the teacher. Qatar has no clock change, and the weekend plan runs on Saturday and Sunday.",
        "Yes, whichever your child understands best. Pakistani families in Qatar usually pick Urdu, Qatari and other Arab families often pick Arabic, and children from international schools in Doha tend to follow English most easily. The Quran is always recited in Arabic; only the explanations change. Tell us your choice when you book.",
        f"After the {FREE2}, the fee is paid monthly in advance. Families in Qatar usually send it by bank transfer or Western Union, or a relative in Pakistan pays by JazzCash, Easypaisa or bank transfer. Card and PayPal are not accepted at the moment. We send the payment details on WhatsApp, and the fees in Qatari riyals are listed on this page.",
        "Yes. If work takes you back to Pakistan or on to another country, nothing about the lessons resets: same female teacher, same lesson plan, same progress. Only the class time moves to suit your new time zone.",
        f"Yes. Teachers are all women, lessons are one-to-one, and the only students are children under 18 and adult women. The class link goes to a parent, parents can join any lesson, and classes are never recorded. The complete rules are on our {FAQ}.",
        f"Yes. Timings change for the month, and we fix the new slot with you before Ramadan starts, working around suhoor, school and iftar. There are no classes on Eid or on Pakistan's public holidays. Our {RAM} has ideas for getting the most out of the month.",
    ],
}

C["bahrain"] = {
    "hero": "Online Quran classes in Bahrain for children and women, taught live by female teachers who explain in English, Urdu or Arabic. Whether you live in Manama, Riffa, Muharraq, Isa Town or Hamad Town, each lesson is one-to-one and booked in Bahrain time. Children start with Noorani Qaida and move on to Quran reading, Tajweed and Hifz, and your first 2 classes are free.",
    "cmp_intro": "Bahrain is small, but a Quran centre still means a fixed time and a car journey. Here is the difference in practice:",
    "cmp_rows": [
        ("Teacher", "A female teacher, every lesson", "Whoever the centre has"),
        ("Weekend travel", "Join from wherever you are that weekend", "Missed when the family is away"),
        ("Attention", "All of the teacher's time on one child", "Split across a group"),
        ("Language", "Choose English, Urdu or Arabic", "Usually the centre's own language"),
        ("Schedule", "Moves with notice inside the week", "Fixed by the centre"),
    ],
    "why_intro": "Bahraini and expat parents alike ask for three things: a woman teaching their child, lessons that survive weekend trips, and progress they can actually hear at home. Every class runs on these rules:",
    "why_card": None,
    "why_try": f"Begin with {FT}, then choose a monthly plan in Bahraini dinars on our {FEESP}.",
    "women_intro": "For many women in Bahrain the best time is mid-morning, after the school run, or after Isha once the children are asleep. You learn alone with a woman teacher, never in a group.",
    "women_cards": [
        ("Start from zero", "If Arabic letters are new to you, the Qaida takes you from the alphabet to joined words, one short lesson at a time."),
        ("Improve or memorise", f"Smooth out your Tajweed, memorise Juz Amma or learn what you are reciting. All options are on our {WOMEN} page."),
    ],
    "times_intro": "Clocks in Bahrain stay on Arabia Standard Time (AST, UTC+3) all year. Our teachers in Pakistan are two hours ahead, so popular Bahrain slots line up like this:",
    "times_who": ["Mothers once the children are at school", "Primary children home from school", "Older children after homework", "Working women and teenagers", "Families travelling on Friday"],
    "times_note": None,
    "tips": [None, None,
        ("Language", "Lessons explained in English, Urdu or Arabic, chosen at booking."),
        ("Payment", "In BHD, paid each month in advance once the 2 free classes are done."),
    ],
    "faq": [
        f"Noorani Qaida, Quran reading (Nazra) and Tajweed cost BHD 15.5 a month for 2 days a week and BHD 23 a month for 4 days a week. The weekend plan (Saturday and Sunday) is also BHD 23. Classes last 25–30 minutes, and the first 2 are free, so you only pay once you choose to continue. Prices for the other courses are in the {FEES}.",
        "Yes, families across the whole island: Manama, Riffa, Muharraq, Isa Town, Hamad Town, Juffair, Saar and the villages in between. Because lessons are online and set in Bahrain time, where you live does not matter. A phone, tablet or laptop with steady internet is enough, and the class link is always sent to a parent.",
        f"Yes. Women in Bahrain learn with us at every level: reading Arabic for the first time, correcting Tajweed, memorising surahs or studying translation and Tafseer. Every lesson is private with a female teacher, and many mothers take theirs during school hours. We do not teach adult men. Read more about our {WOMEN}.",
        "Lessons are booked in Arabia Standard Time (AST, UTC+3), mostly after school, in the evening and at weekends, with weekday mornings available too. Pakistan is two hours ahead, so a 5:00 pm lesson in Manama is 7:00 pm for your teacher. Bahrain has no daylight saving, so the slot stays fixed all year. Our weekend plan uses Saturday and Sunday.",
        "Yes. Each teacher explains in English, Urdu or Arabic, and we match your child to the one that fits. Pakistani families in Bahrain often prefer Urdu, Bahraini and other Arab families usually choose Arabic, and children in English-medium schools tend to follow English best. Recitation itself is always in Arabic.",
        f"The fee is monthly and paid in advance, starting after your {FREE2}. From Bahrain, most families use a bank transfer or Western Union; others have a relative in Pakistan pay through JazzCash, Easypaisa or a bank transfer. We do not take cards or PayPal right now. Payment details come on WhatsApp, and the dinar prices are in the fees table on this page.",
        "Yes. Plenty of families in Bahrain are here on work contracts. If you move back to Pakistan, or on to another country, your child stays with the same female teacher, at the same point in the same lesson plan. We just reset the class time for your new time zone.",
        f"Yes. Only women teach, lessons are always one-to-one, and our students are girls and boys under 18 and adult women. Parents receive the class link and timing, can sit in whenever they like, and no class is ever recorded. Our {FAQ} sets out every rule.",
        f"Yes. Ramadan timings differ, so before the month starts we agree a new slot with you that fits around suhoor, school and iftar. Classes pause on Eid and on Pakistan's public holidays. For ideas on using the month well, see our {RAM}.",
    ],
}

C["kuwait"] = {
    "hero": "Our female teachers give live, one-to-one online Quran classes in Kuwait to children and women, explaining in English, Urdu or Arabic. Families in Kuwait City, Hawalli, Salmiya, Farwaniya, Jahra and Ahmadi book a slot in Kuwait time and learn at home, from Noorani Qaida to Quran reading, Tajweed and Hifz. The first 2 classes are free.",
    "cmp_intro": "Before choosing, many parents in Kuwait weigh up a nearby Quran centre against lessons at home. The main differences:",
    "cmp_rows": [
        ("Teacher", "A woman teacher for every child", "Not always a woman"),
        ("Travel", "No car, no heat, no parking", "Traffic and summer heat each way"),
        ("Attention", "The teacher hears every line your child reads", "One teacher, many children"),
        ("Summer", "Daily lessons through the holidays", "May close or cut its hours"),
        ("Schedule", "Set around your family's week", "The centre sets the times"),
    ],
    "why_intro": "What Kuwaiti and expat parents ask about first is who teaches, who can see the class, and whether lessons will still run in the summer. Our answer is the same set of rules for every class:",
    "why_card": None,
    "why_try": f"Try {FT} first; if your child is happy, choose a plan in Kuwaiti dinars on our {FEESP}.",
    "women_intro": None,
    "women_cards": None,
    "times_intro": "Kuwait stays on Arabia Standard Time (AST, UTC+3) all year round. With Pakistan two hours ahead, these are the Kuwait slots families book most:",
    "times_who": ["Mothers in the quiet mid-morning", "Children straight after school", "Children after tuition or sport", "Working women, teenagers revising", "Relaxed weekend lessons"],
    "times_note": None,
    "tips": [
        ("Weekend", "Friday and Saturday off, so weekly lessons fit Sunday to Thursday."),
        None,
        ("Language", "Explained in Arabic, Urdu or English, as you prefer."),
        ("Payment", "KWD, monthly in advance, after your 2 free classes."),
    ],
    "faq": [
        f"In Kuwaiti dinars, Noorani Qaida, Quran reading (Nazra) and Tajweed are KWD 12.5 a month at 2 days a week, KWD 18.5 at 4 days a week and KWD 18.5 on the weekend plan (Saturday and Sunday). Lessons run 25–30 minutes. You start with 2 free classes and pay only if you continue. Hifz and Tafseer are listed in the {FEES}.",
        "Yes. Families join from all over Kuwait, including Kuwait City, Hawalli, Salmiya, Farwaniya, Jahra, Ahmadi, Mangaf and Fahaheel. Nobody has to drive anywhere: the lesson runs on a phone, tablet or laptop at home, set in Kuwait time. Parents receive the class link and timing directly.",
        f"Yes. Women in Kuwait study with a female teacher at every stage, from learning the Arabic letters to Tajweed, memorising surahs, or translation and Tafseer. Lessons are private and one-to-one, and a popular time is while the children are at school. We do not take adult men. See our {WOMEN}.",
        "We teach after school, in the evenings, at weekends and on weekday mornings, all in Arabia Standard Time (AST, UTC+3). With Pakistan two hours ahead, an 8:30 pm lesson in Kuwait is 10:30 pm for the teacher. Kuwait has no clock change, so your slot never moves, and our weekend plan is Saturday and Sunday.",
        "Yes. You choose the language of explanation: Urdu is the usual pick for Pakistani families in Kuwait, Kuwaiti and other Arab families often go with Arabic, and English suits children at international schools. Whatever the choice, the Quran is read in Arabic. Mention your preference when booking and we will assign a matching teacher.",
        f"Fees are paid monthly in advance, beginning after the {FREE2}. Families in Kuwait normally pay by bank transfer or Western Union, or ask a relative in Pakistan to pay by JazzCash, Easypaisa or bank transfer. We cannot take card or PayPal payments yet. We share the account details on WhatsApp, and the fees in Kuwaiti dinars are shown on this page.",
        "Yes. Many expat families in Kuwait eventually move, and the lessons move with them. Back in Pakistan or in a new country, your child carries on with the same female teacher and lesson plan, from exactly where they stopped. We only change the class time to fit the new time zone.",
        f"Yes. All teachers are women, every lesson is one-to-one, and enrolment is limited to under-18s and adult women. A parent always gets the class link and timing, any parent may watch a lesson, and we do not record classes. See the full rules on our {FAQ}.",
        f"Yes. Class times shift in Ramadan; we settle the new time with you before the month, around suhoor, school and iftar. Eid and Pakistan's public holidays are days off. Our {RAM} has ideas to make the month count.",
    ],
}

C["oman"] = {
    "hero": "Families across Oman, from Muscat and Seeb to Salalah, Sohar, Nizwa and Sur, use Quran Online Tarteel for online Quran classes taught one-to-one by female teachers. Children and women learn in Oman time, with explanations in English, Urdu or Arabic, starting from Noorani Qaida and going on to Quran reading, Tajweed and Hifz. Your first 2 classes are free.",
    "cmp_intro": "Outside the big towns a Quran class can be hard to find at all. Compared with a local class in Oman, online lessons look like this:",
    "cmp_rows": [
        ("Teacher", "Female, for every student", "Depends on the class"),
        ("Location", "Same lesson in Muscat or a village", "Only where a class is running"),
        ("Attention", "Undivided, one-to-one", "Shared with a group"),
        ("Language", "Explanations in English, Urdu or Arabic", "Usually Arabic"),
        ("Schedule", "Booked around your week", "Set by the class"),
    ],
    "why_intro": None,
    "why_card": None,
    "why_try": f"Start with {FT}, then choose a plan in Omani rials on our {FEESP}.",
    "women_intro": None,
    "women_cards": None,
    "times_intro": "Oman runs on Gulf Standard Time (GST, UTC+4) and never changes its clocks. Pakistan is just one hour ahead, so nearly any time of day in Oman works for our teachers. Some common choices:",
    "times_who": ["Mothers during school hours", "Children home from school", "Children after Asr and homework", "Women after the evening routine", "Weekend Hifz and revision"],
    "times_note": "Because the clocks never change, your lesson keeps the same time all year. In Ramadan, with shorter school days, most families move the class to after Iftar.",
    "tips": [
        ("Weekend", "Friday and Saturday; the school week, and most lessons, run Sunday to Thursday."),
        None,
        ("Language", "Your choice of English, Urdu or Arabic."),
        ("Payment", "In OMR, monthly in advance, after the 2 free classes."),
    ],
    "faq": [
        f"A month of Noorani Qaida, Quran reading (Nazra) or Tajweed is OMR 15.5 for 2 days a week and OMR 23.5 for 4 days a week; the weekend plan (Saturday and Sunday) is OMR 23.5 too. Each class is 25–30 minutes. Your first 2 classes are free, and every other course is priced in the {FEES}.",
        "Yes. Students join from Muscat, Seeb, Barka, Sohar, Nizwa, Ibri, Sur and Salalah, and from small towns with no Quran class nearby. Lessons are online and set in Oman time, so distance from Muscat makes no difference. A phone, tablet or laptop and a steady connection are all you need.",
        f"Yes. A woman in Oman can learn to read from the beginning, improve her Tajweed, memorise surahs, or study translation and Tafseer, always alone with a female teacher. Many choose a morning slot while children are at school. Adult men are not enrolled. Full details are on our {WOMEN} page.",
        "Anything from weekday mornings to after school, evenings and weekends, all booked in Gulf Standard Time (GST, UTC+4). Pakistan is only one hour ahead, so a 3:00 pm lesson in Muscat is 4:00 pm for the teacher, and almost every slot from morning to evening is easy to book. Oman has no clock change, and the weekend plan runs on Saturday and Sunday.",
        "Yes. Teachers explain in English, Urdu or Arabic. Omani families mostly choose Arabic, Pakistani families in Oman often choose Urdu, and English works well for children at private and international schools. The Quran is always recited in Arabic, whichever language the teacher explains in. Let us know when you book.",
        f"Payment is monthly and in advance, starting once your {FREE2} are done. From Oman, families usually send a bank transfer or use Western Union, or a relative in Pakistan pays by JazzCash, Easypaisa or bank transfer. Card and PayPal payments are not available for now. We send the details on WhatsApp; fees in Omani rials are on this page.",
        "Yes. If your family returns to Pakistan or moves elsewhere, your child stays with the same female teacher and picks up the lesson plan where it stopped. Moving from Oman to Pakistan only shifts the clock by one hour, so the class time usually barely changes.",
        f"Yes. Every teacher is a woman and every class is one-to-one, and we teach only girls and boys under 18 and adult women. The class link and time are sent to a parent, never to the child; any parent may sit in; nothing is recorded. The full rules are on our {FAQ}.",
        f"Yes, with new timings for the month. Before Ramadan begins we agree a slot that fits suhoor, school and iftar in Oman. Classes are off for Eid and on Pakistan's public holidays. For ways to make the month count, read our {RAM}.",
    ],
}

C["ireland"] = {
    "hero": "Online Quran classes in Ireland for children and women, with female teachers who teach one student at a time and explain in clear English, or in Urdu or Arabic if you prefer. Families in Dublin, Cork, Galway, Limerick, Waterford and smaller towns book lessons in Irish time, from Noorani Qaida to Quran reading, Tajweed and Hifz. Your first 2 classes are free.",
    "cmp_intro": "For a lot of Muslim families in Ireland the choice is between a weekend class at the mosque and lessons at home. Here is how they differ:",
    "cmp_rows": [
        ("Teacher", "A woman teacher every time", "Depends on the mosque"),
        ("Distance", "No journey at all", "Can mean a long drive from a small town"),
        ("Attention", "One child, full attention", "Often a large class"),
        ("Days", "Any weekday, or the weekend", "Mostly Saturday or Sunday"),
        ("Pace", "Matched to your child", "Matched to the class"),
    ],
    "why_intro": "Parents in Ireland usually ask three things: is the teacher a woman, will my child understand the English, and can lessons happen on a weekday without a long drive? Every class follows these rules:",
    "why_card": ("A teacher wherever you live in Ireland", "Whether you live in Dublin, a commuter town or rural Kerry, you get the same teacher, the same lessons and the same WhatsApp updates."),
    "why_try": f"Start with {FT}, then pick a monthly plan in euro on our {FEESP}.",
    "women_intro": "Women in Ireland often take an evening lesson after work, or a morning one once the children are in school. Each class is private and one-to-one, and the teacher is always a woman.",
    "women_cards": [
        ("Never learned as a child?", "Plenty of women in Ireland grew up without Quran lessons. The Qaida starts at the alphabet, and nobody else is in the room."),
        ("Grow from reading to Tajweed", f"Once you can read, move on to Tajweed rules, memorising surahs or the meaning of what you recite. Our {WOMEN} page lists every option."),
    ],
    "times_intro": None,
    "times_who": ["Mothers after the school run", "Primary children after school", "Children once homework is done", "Secondary students, working women", "Saturday morning lessons"],
    "times_note": None,
    "tips": [None, None,
        ("Language", "Explained in English, with Urdu or Arabic on request."),
        ("Payment", "In euro, monthly in advance, after the 2 free classes."),
    ],
    "faq": [
        f"Noorani Qaida, Quran reading (Nazra) and Tajweed cost €40 a month for 2 days a week, or €55 a month for 4 days a week or the weekend plan (Saturday and Sunday). Classes are 25–30 minutes long. The first 2 classes are free, and you can see Hifz and Tafseer prices in the {FEES}.",
        "Yes. We teach families in Dublin, Cork, Galway, Limerick and Waterford, and in towns like Athlone, Dundalk and Ennis where a mosque class may be a long drive away. Lessons are online and set in Irish time, so any laptop, tablet or phone with a steady connection will do.",
        f"Yes. Women in Ireland can learn to read the Quran from the beginning, improve Tajweed, memorise surahs, or study translation and Tafseer, always with a female teacher and never in a group. Mornings during school hours and evenings after work are both common. We do not enrol adult men. See our {WOMEN}.",
        "Lessons are set in Irish time: GMT in winter and Irish Standard Time (IST, UTC+1) in summer. Pakistan is 5 hours ahead in winter and 4 in summer, so the easiest slots are weekday mornings, straight after school, early evening and weekend mornings. A late evening in Ireland is close to midnight or later in Pakistan, so ask us first if you need one. When the clocks change, your class keeps its Irish time and we adjust the teacher's side.",
        "Yes. Children who grew up in Ireland and study through English at school follow our English explanations easily, and many Pakistani and Arab mothers prefer Urdu or Arabic for their own lessons. We do not teach through Irish. The Quran itself is always read in Arabic. Tell us which language you want when you book.",
        f"The fee is paid monthly in advance, after your {FREE2}. Families in Ireland usually pay by bank transfer or Western Union, or a relative in Pakistan pays by JazzCash, Easypaisa or bank transfer. Card and PayPal are not accepted at the moment. We send the payment details on WhatsApp, and the prices in euro are on this page.",
        None,
        f"Yes. Our teachers are all women and every lesson is one-to-one. We teach only children under 18 and adult women. The class link and time go to a parent, parents may join any lesson, and lessons are never recorded. Every rule is on our {FAQ}.",
        f"Yes. In Ramadan we agree new class times with you before the month starts, built around suhoor, school and iftar. There are no classes on Eid or on Pakistan's public holidays. Our {RAM} has practical ideas for the month.",
    ],
}

# ---- round 3b: New Zealand, South Africa, Philippines ----

C["new-zealand"] = {
    "hero": "Quran Online Tarteel's online Quran classes in New Zealand pair one child, or one woman, with one female teacher in a live lesson booked in New Zealand time. From Auckland, Wellington and Christchurch to Hamilton and towns far from a mosque, students go from Noorani Qaida to Quran reading, Tajweed and Hifz, with explanations in English, Urdu or Arabic. The first 2 classes are free.",
    "cmp_intro": "In much of New Zealand the nearest mosque class is a weekend drive away. Side by side with online lessons:",
    "cmp_rows": [
        ("Teacher", "A woman, every single lesson", "Whoever the mosque has"),
        ("Distance", "Zero, the lesson comes to you", "Often a long drive each way"),
        ("Days", "Weekday evenings or weekend afternoons", "Mostly weekends"),
        ("Attention", "Every line your child reads is heard", "Shared across a group"),
        ("Pace", "Slows down or speeds up for your child", "Follows the whole class"),
    ],
    "why_intro": "Kiwi Muslim parents mostly ask for a female teacher, explanations their child understands in English, and lessons on school nights without a trip to the mosque. These rules come with every class:",
    "why_try": f"Try {FT} before you commit, then pick a plan in New Zealand dollars on our {FEESP}.",
    "kids_intro": "Kids in New Zealand learn around school terms, sport and homework. Most follow the path below, and after the free trial the teacher places your child at the right step:",
    "kids_cards": [None, ("English first, Arabic always", "Lessons are explained in the English your child uses at school, and every word of the Quran is read in Arabic."), None, ("A parent holds the link", "The class link comes to you, not your child, and you are welcome to watch any lesson.")],
    "faq": [
        f"In New Zealand dollars: NZ$75 a month for 2 days a week, NZ$110 for 4 days a week, and NZ$110 for the weekend plan (Saturday and Sunday), for Noorani Qaida, Quran reading (Nazra) and Tajweed. Each class is 25–30 minutes. The first 2 classes are free, so you only pay if you carry on. Hifz and Tafseer prices are in the {FEES}.",
        "Yes. Students join from Auckland, Wellington, Christchurch, Hamilton, Tauranga, Dunedin and Palmerston North, and from towns where the nearest mosque is hours away. Every lesson is online and set in New Zealand time; a laptop, tablet or phone with a steady connection is all it takes.",
        f"Yes. Women in New Zealand can begin with the Arabic letters, polish Tajweed, memorise surahs or study translation and Tafseer, always one-to-one with a female teacher. Many sisters book an evening lesson once the children are asleep, which is daytime for our teachers. We do not enrol adult men. More on our {WOMEN}.",
        "Lessons are set in New Zealand time (NZST, UTC+12, or NZDT, UTC+13 in summer). Pakistan is 7 hours behind, or 8 during New Zealand daylight saving, so a 4:30 pm lesson in Auckland is 8:30 or 9:30 am for the teacher. That makes after-school and evening slots the easiest to book. Early mornings and weekend mornings in New Zealand fall in Pakistan's night, so ask us first if you need one.",
        "Yes. Children raised in New Zealand follow our English explanations easily, while some Pakistani and Arab mothers choose Urdu or Arabic for their own lessons. Recitation is always in Arabic. Let us know your choice when booking and we will pair you with a matching teacher.",
        f"After your {FREE2}, fees are paid monthly in advance. From New Zealand, families usually pay by bank transfer or Western Union, or a relative in Pakistan pays through JazzCash, Easypaisa or bank transfer. Card and PayPal payments are not possible at the moment. We send the payment details on WhatsApp, and the fees in New Zealand dollars are on this page.",
        None,
        f"Yes. Only women teach, each class has one student, and we enrol only under-18s and adult women. Parents get the class link and timing, can watch any lesson, and classes are never recorded. Every rule is written out on our {FAQ}.",
        f"Yes. Before Ramadan we agree new class times with you, fitted around suhoor, school and iftar in New Zealand. Eid and Pakistan's public holidays are days off. Our {RAM} has ideas to help your family make the most of the month.",
    ],
}

C["south-africa"] = {
    "hero": "South African families use Quran Online Tarteel for online Quran classes in South Africa, taught one-to-one by female teachers in English, Urdu or Arabic. From Johannesburg, Cape Town, Durban and Pretoria to smaller towns, children and women book lessons in South African time and work through Noorani Qaida, Quran reading, Tajweed and Hifz. Your first 2 classes are free.",
    "why_intro": "Parents in South Africa often already have a madressa in mind. What they add with us is a woman teacher, clear English and one-to-one attention on reading. These rules apply to every class:",
    "why_try": f"Start with {FT}; if it works for your child, choose a plan in rand on our {FEESP}.",
    "kids_intro": "Children in South Africa juggle school, madressa and homework. Most of them move through these stages, and the teacher finds your child's starting point in the free trial:",
    "times_who": ["Mothers once the house is quiet", "Children straight from school", "Children after madressa", "Teens and working women", "Saturday catch-up and revision"],
    "tips": [None, None,
        ("Language", "Taught in English, or Urdu or Arabic on request."),
        ("Payment", "In rand, monthly in advance, after the 2 free classes."),
    ],
    "faq": [
        f"Noorani Qaida, Quran reading (Nazra) and Tajweed are R 670 a month for 2 days a week, R 1,000 for 4 days a week and R 1,000 for the weekend plan (Saturday and Sunday). Lessons last 25–30 minutes. You get 2 free classes first and pay only if you continue; the other courses are in the {FEES}.",
        "Yes. Families learn with us from Johannesburg, Lenasia, Pretoria, Cape Town, Durban, Pietermaritzburg, Gqeberha (Port Elizabeth) and Polokwane. Lessons are online and set in South African time, so there is no need for a madressa nearby. You need a laptop, tablet or phone and stable internet.",
        f"Yes. A woman in South Africa can start with the Arabic letters, sharpen her Tajweed, memorise surahs or study translation and Tafseer, always privately with a female teacher. Mornings after the school run are a common choice. Adult men are not enrolled. See our {WOMEN} for every option.",
        "Lessons are booked in South African Standard Time (SAST, UTC+2), on weekday mornings, after school, in the early evening and at weekends. Pakistan is 3 hours ahead, so a 4:30 pm lesson in Johannesburg is 7:30 pm for the teacher. South Africa keeps the same clock all year, so your slot never shifts. Tell us your city and preferred time when you book.",
        "Yes. Most children in South Africa are schooled in English, so that is what our teachers usually explain in, with Urdu or Arabic available too. We do not teach in Afrikaans, isiZulu or other local languages. The Quran is always read in Arabic. Share your child's age and level when you book and we will choose the right teacher.",
        f"Fees are monthly and paid in advance, starting after the {FREE2}. Families in South Africa generally pay by bank transfer or Western Union, or a relative in Pakistan pays by JazzCash, Easypaisa or bank transfer. We do not accept card or PayPal for now. Payment details are shared on WhatsApp, and the fees in rand are listed on this page.",
        None,
        f"Yes. Every teacher is a woman, each lesson is one-to-one, and our students are only children under 18 and adult women. A parent receives the class link and time, any parent can sit in, and classes are not recorded. The full rules are on our {FAQ}.",
        f"Yes. Timings change for the month, so before Ramadan we agree a new slot that fits suhoor, school and iftar. There are no classes on Eid or on Pakistan's public holidays. For a plan to make the month count, see our {RAM}.",
    ],
}

C["philippines"] = {
    "hero": "Filipino Muslim families in Metro Manila, Mindanao, Cebu and across the islands use Quran Online Tarteel for online Quran classes in the Philippines, taught one-to-one by female teachers in Philippine time. Boys and girls under 18 and adult women can join, starting from Noorani Qaida and moving on to Quran reading, Tajweed and Hifz. Your first 2 classes are free.",
    "cmp_intro": "A local madrasah and online lessons can work side by side. This is how they differ for most Filipino Muslim families:",
    "cmp_rows": [
        ("Teacher", "A female teacher for every student", "Depends on the madrasah"),
        ("Class size", "Just your child and the teacher", "Usually a group"),
        ("Travel", "Learn from home, even in the rainy season", "Travel there and back"),
        ("Schedule", "Days and times that suit your family", "Fixed class timings"),
        ("Pace", "Adjusted to each student", "Set for the whole group"),
        ("Community", "Online only", "Learn alongside local children"),
    ],
    "why_intro": "From Cotabato to Metro Manila, parents tell us what matters most: a woman teaching their child, English they can follow, and a lesson time that fits around school. Every class keeps to these rules:",
    "why_try": f"Book {FT} first, then pick a monthly plan in pesos on our {FEESP}.",
    "women_intro": "Filipino Muslim women often pick a late-morning lesson after the children leave for school, or a quiet evening slot. You learn alone with a female teacher, starting from the very first letter if you need to.",
    "kids_intro": "In the Philippines, Quran lessons fit around the school day and family life. Most children move through these stages, and the teacher sees where your child should start during the free trial:",
    "times_intro": "Every class is booked in Philippine Standard Time (UTC+8). These are the slots families in the Philippines choose most often:",
    "times_note": "Our teachers are three hours behind Manila, so Philippine afternoons and evenings land inside their working day. With no clock changes in the Philippines, a booked time stays the same all year.",
    "faq": [
        f"In pesos, Noorani Qaida, Quran reading (Nazra) and Tajweed cost ₱2,600 a month at 2 days a week, ₱3,900 at 4 days a week and ₱3,900 on the weekend plan (Saturday and Sunday). Classes run 25–30 minutes. The first 2 classes are free, so there is nothing to pay until you decide to continue. Hifz and Tafseer prices are in the {FEES}.",
        "Yes. Students join from Metro Manila, Cebu and Davao, from Cotabato, Marawi and Zamboanga, and from Sulu, Basilan and Tawi-Tawi. Lessons are online and set in Philippine time, so even a small island town is no problem. A phone, tablet or laptop with a steady connection is all you need.",
        f"Yes. A Filipino Muslim woman can learn to read from the first letter, improve her Tajweed, memorise surahs or study translation and Tafseer, always in a private lesson with a female teacher. Late mornings while the children are at school are popular. Adult men are not enrolled. Read more on our {WOMEN} page.",
        "We teach in the late morning, after school, in the evening and at weekends, all set in Philippine Standard Time (UTC+8). Pakistan is three hours behind, so a 6:00 pm lesson in Manila is 3:00 pm for the teacher, and afternoons and evenings are the easiest to book. Very early Philippine mornings are before dawn in Pakistan, so ask us first. There are no clock changes, so your time stays fixed all year.",
        None,
        f"Fees are paid monthly in advance, and we send the payment details on WhatsApp after your {FREE2}. From the Philippines, families usually use a bank transfer or Western Union, or a relative in Pakistan pays through JazzCash, Easypaisa or bank transfer. Card and PayPal are not accepted for now. The fees in Philippine pesos are listed on this page.",
        "Yes. Most children in the Philippines study in English at school, so English is the usual language of explanation, with Urdu or Arabic available on request. We do not teach in Filipino, Maranao, Tausug or other local languages. The Quran is always recited in Arabic. Tell us your child's age and level when you book and we will match the right teacher.",
        None,
        None,
    ],
}
