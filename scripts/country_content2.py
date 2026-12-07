"""Country-specific text for the 6 remaining country pages (USA, UK, Canada, Australia, Philippines, Pakistan).
Used by country_unique2.py. Plain facts only: time zones, school routines, cities. No invented numbers."""

L = lambda h, t: f'<a href="../{h}" class="in-link">{t}</a>'

C = {}

C["usa"] = dict(
    kids=[
        ("After school, before sports", "Most US children are home by mid-afternoon and then have homework, sports or tutoring. A 30-minute lesson straight after school or right after dinner fits before the evening gets busy."),
        ("Next to Sunday school", "Many children already attend a weekend Islamic school at their masjid. Weekday online lessons add one-to-one correction, and the teacher can revise what Sunday school set."),
        ("Summer break is catch-up time", "The long US summer break, roughly June to August, is when many families add extra days a week and finish the Qaida or a set of surahs faster."),
        ("Coast to coast, same teacher", "Whether you live in New Jersey, Houston, Chicago, Dearborn or the Bay Area, the class works the same way, and the time is set in your own time zone."),
    ],
    compare_intro="Weekend Islamic schools are an important part of Muslim life in America, and many families use both. This is where weekday one-to-one lessons help:",
    compare=[
        ("Teacher", "Always a female teacher", "Depends on the masjid or school"),
        ("Practice through the week", "Several short lessons on weekdays", "One longer session at the weekend"),
        ("Correction", "Every line heard one-to-one", "Shared across a class"),
        ("Getting there", "No driving or traffic", "A drive across town, sometimes in snow"),
        ("Summer", "Lessons continue, or speed up", "Many programmes pause"),
        ("Community", "Online only", "Meet Muslim friends in person"),
    ],
)

C["uk"] = dict(
    kids=[
        ("Instead of the evening madrasah rush", "Many British Muslim children go to an evening madrasah straight after school. An online lesson at home gives the same daily Quran time without the drive, and one-to-one correction instead of a large class."),
        ("Fitted around the UK school day", "School usually finishes in the mid-afternoon, so a 4:30 or 5 pm lesson suits most children, with time left for homework and dinner."),
        ("Half-terms and holidays", "Half-term weeks and the long summer holiday are a good time to add extra lessons. If you visit Pakistan for the summer, the class simply moves to your new time zone."),
        ("From Birmingham to Bradford", "Families in London, Birmingham, Manchester, Bradford, Leicester, Luton and Blackburn all join the same way, and siblings can be booked back to back."),
    ],
)

C["canada"] = dict(
    kids=[
        ("No winter drives to the masjid", "On snowy evenings in Toronto, Ottawa or Calgary, getting children to a Quran class can be hard. Online lessons happen at home, whatever the weather."),
        ("After school or after dinner", "Most Canadian children are home by mid-afternoon. A lesson before homework or a short lesson after dinner keeps the daily routine simple."),
        ("Next to weekend Islamic school", "Many children in the GTA, Montreal and Vancouver attend weekend classes at their masjid. Weekday lessons add one-to-one correction and steady practice between weekends."),
        ("Summer break and visits home", "The summer break, usually July and August, is a good time to add lessons. If you visit family abroad, the class continues at an adjusted time."),
    ],
    women="Sisters across Canada learn privately with a female teacher, often before the work day starts or after the children are asleep. Lessons are explained in English, Urdu or Arabic, so they suit newcomers and Canadian-born women alike.",
    women_cards=[
        ("For newcomers to Canada", "If you have recently moved and do not yet know a local teacher, you can start straight away from home, with explanations in Urdu or Arabic if you prefer."),
        ("For women who already read", f"Fluent readers can move on to {L('online-tajweed-classes/', 'Tajweed')}, the {L('online-hifz-program/', 'Hifz program')} or {L('quran-translation-tafseer-classes/', 'Tafseer')}. See all options for {L('online-quran-classes-for-women/', 'women')}."),
    ],
    compare_intro="Weekend Islamic schools across Canada do valuable work, and many families keep their children in both. Here is where one-to-one online lessons are different:",
    compare=[
        ("Teacher", "Always a female teacher", "Depends on the school"),
        ("Practice", "Short lessons through the week", "Once a week, at the weekend"),
        ("Correction", "Every line heard one-to-one", "Shared across a class"),
        ("Winter", "No driving in snow", "Classes depend on the roads"),
        ("Language", "English, Urdu or Arabic", "Usually English"),
        ("Community", "Online only", "Meet other Muslim children"),
    ],
)

C["australia"] = dict(
    kids=[
        ("After school in your own state", "Children usually finish school in the mid-afternoon. Because our teachers are in Pakistan, an after-school lesson in Sydney or Melbourne falls in the late morning for the teacher, which suits everyone."),
        ("Term breaks for extra lessons", "Australian schools run in four terms. Many families add extra lessons in the term breaks and the long summer holiday from December to January."),
        ("Weekend madrasah plus weekday practice", "Children in Lakemba, Auburn, Broadmeadows or Dandenong often attend a weekend madrasah. Weekday lessons give one-to-one correction between weekends."),
        ("Perth, Brisbane, Adelaide too", "The class time is always booked in your own time zone, whether you are in Perth, Brisbane, Adelaide or regional Australia."),
    ],
    women="Australian sisters often learn in the evening after work or once children are in bed. Because Pakistan is behind Australia, an evening lesson in Sydney or Melbourne is still the afternoon for your teacher.",
    women_cards=[
        ("Evening lessons that suit both sides", "A 7 or 8 pm lesson in Sydney is mid-afternoon in Pakistan, so there is plenty of choice in the evening for working women and mothers."),
        ("For women who already read", f"Fluent readers can move on to {L('online-tajweed-classes/', 'Tajweed')}, the {L('online-hifz-program/', 'Hifz program')} or {L('quran-translation-tafseer-classes/', 'Tafseer')}. See all options for {L('online-quran-classes-for-women/', 'women')}."),
    ],
    why=("For many Australian Muslim parents, three things decide which academy they trust: a female teacher, a time that suits their state, and a class that stays private. These rules apply to every lesson.",
         [("The time difference works in your favour", "Pakistan is several hours behind the east coast, so after-school and evening times in Australia are normal daytime hours for our teachers. Nobody teaches or learns half asleep."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then choose a plan on our {L('fees/', 'fees page')}, shown in AUD.")]),
)

C["philippines"] = dict(
    how=[
        ("p", f"An online Quran class in the Philippines is a live video lesson with a {L('female-quran-teachers/', 'female Quran teacher')}. Teacher and student look at the same Quran page, the student reads, and each mistake is corrected straight away, with a short practice task for the next day."),
        ("From Mindanao to Metro Manila", "Families in Cotabato, Marawi, Zamboanga, Davao, Jolo and Metro Manila can all join the same way. In places where a trained female Quran teacher is hard to find nearby, an online class brings one to your home."),
        ("Explained in English", "Many Filipino Muslim families speak English at school and at work, so our teachers explain the letters and rules in clear English. The Quran itself is always read in Arabic."),
        ("Who can join", "Boys and girls under 18 and adult women, from complete beginners to students working on Tajweed or Hifz. We do not enrol adult men."),
    ],
    kids=[
        ("After school, before dinner", "The Philippines is three hours ahead of Pakistan, so a 4 or 5 pm lesson after school is the early afternoon for the teacher, an easy time for both."),
        ("Next to the local madrasah", "Many children attend a weekend madrasah or Arabic and Islamic values lessons at school. Online lessons add daily one-to-one reading practice at home."),
        ("A phone is enough to start", "A smartphone with headphones and a steady connection is enough for a young child's lesson. A tablet or laptop makes the Quran page easier to see later."),
        ("For children of OFW families", "If one parent works abroad, the other parent can still keep a fixed Quran routine at home, and the parent abroad can join the WhatsApp updates."),
    ],
    women="Many Filipino Muslim women learn in the morning once the children are at school, or late in the evening. Every class is private and one-to-one with a female teacher, and you can start from the first letter.",
    women_cards=[
        ("Learning with a busy household", "Short 30-minute lessons fit between school runs, work and family. You can keep your camera off and still have every letter checked."),
        ("For women who already read", f"Fluent readers can move on to {L('online-tajweed-classes/', 'Tajweed')}, the {L('online-hifz-program/', 'Hifz program')} or {L('quran-translation-tafseer-classes/', 'Tafseer')}. See all options for {L('online-quran-classes-for-women/', 'women')}."),
    ],
    why=("Filipino Muslim parents usually want three things: a female teacher, clear explanations in English, and a time that fits the school day. These rules apply to every class.",
         [("A small time difference", "With Pakistan only three hours behind, morning, afternoon and evening times in the Philippines all fall inside our teachers' normal working day."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then choose a plan on our {L('fees/', 'fees page')}, shown in PHP.")]),
)

C["pakistan"] = dict(
    kids=[
        ("After school, before tuition", "Most schools in Pakistan finish by early afternoon, and many children have tuition in the evening. A lesson after lunch or before tuition keeps the Quran in the day without rushing."),
        ("Instead of waiting for the Qari sahib", "Families who used to wait for a Qari sahib to come home can book a fixed time with a female teacher instead, so there is no waiting and no stranger in the house."),
        ("Summer vacations", "The long summer vacations are a good time to add extra days and finish the Qaida or Juz Amma faster. Lessons continue even if you are visiting family in another city."),
        ("Karachi to Peshawar, same class", "Families in Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad, Multan and Peshawar all join the same way, with explanations in Urdu or English."),
    ],
)
