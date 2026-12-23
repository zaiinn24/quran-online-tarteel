"""Fourth uniqueness pass: Australia, Canada, USA (the first-built country pages, different section layout).
Exact old -> new paragraph swaps plus FAQ answers. Facts unchanged; no em dashes. Used by country_unique4.py."""

FT = '<a href="../free-trial/" class="in-link">2 free trial classes</a>'
FEESP = '<a href="../fees/" class="in-link">fees page</a>'
FP = '<a href="../fees/" class="in-link">fees and plans</a>'
FEES = '<a href="../fees/" class="in-link">fees table for every course</a>'
WOMEN = '<a href="../online-quran-classes-for-women/" class="in-link">online Quran classes for women</a>'
FREE2 = '<a href="../free-trial/" class="in-link">2 free classes</a>'
HOME = '<a href="../" class="in-link">Quran Online Tarteel</a>'
TAJ = '<a href="../online-tajweed-classes/" class="in-link">Tajweed</a>'
HIFZ = '<a href="../online-hifz-program/" class="in-link">Hifz program</a>'
TAF = '<a href="../quran-translation-tafseer-classes/" class="in-link">Tafseer</a>'
WOM = '<a href="../online-quran-classes-for-women/" class="in-link">women</a>'
OLD_READ = f"<h3>For women who already read</h3><p>Fluent readers can move on to {TAJ}, the {HIFZ} or {TAF}. See all options for {WOM}.</p>"
OLD_TZ = "Every class is booked in your local time. Tell us your city when you book and the teacher is matched to your time zone."

R = {}
F = {}

R["australia"] = [
    ("Quran Online Tarteel offers live one-to-one online Quran classes in Australia for children and women, taught only by female teachers. Lessons run in your own time zone, from Sydney and Melbourne to Brisbane, Adelaide and Perth, and cover Noorani Qaida, Quran reading, Tajweed and Hifz. Boys and girls under 18 and adult women can join. Your first 2 classes are free.",
     "From Sydney and Melbourne to Brisbane, Adelaide and Perth, Muslim families book online Quran classes in Australia with Quran Online Tarteel: one student, one female teacher, and a lesson set in your own state's time. Boys and girls under 18 and adult women learn Noorani Qaida, Quran reading, Tajweed and Hifz, and the first 2 classes are free."),
    (f"Online Quran classes in Australia are live video lessons in which one student learns to read, recite or memorise the Quran with one teacher over the internet. It is a full online Quran course you take from home: the student sees the Quran page on screen, repeats after the teacher and is corrected straight away. At {HOME}, every teacher is female and every class is one-to-one.",
     f"Think of it as a private Quran tutor who visits through the screen. Online Quran classes in Australia are live video lessons where the student opens the same Quran page as the teacher, reads aloud and hears each mistake corrected on the spot. It is a complete online Quran course taken from home, and at {HOME} the teacher is always a woman and the lesson is always one-to-one."),
    ("The teacher starts with revision, teaches a new part, listens to the student read it back and sets short practice for next time. Notes are kept so each lesson continues from the last.",
     "A typical lesson opens with a quick look back at last time, moves to one new piece, has the student read it back until it is right, and closes with a little homework. The teacher keeps notes, so nothing is repeated or skipped."),
    ("Boys and girls under 18 and adult women can join, from first letters to fluent recitation. We do not enrol adult men, which keeps every class comfortable for families and women.",
     "Girls and boys up to 17, and women of any age, from Year 1 beginners to confident readers. Adult men are not enrolled, so every class stays comfortable for children, mothers and sisters."),
    ("Online Quran classes for kids in Australia fit around school, sport and family time. Most children follow this path, and the teacher places your child at the right stage after the free trial:",
     "Online Quran classes for kids in Australia slot in between school, Saturday sport and family time. The usual path is below; the free trial shows the teacher which stage your child starts at:"),
    (OLD_READ, f"<h3>Already reading? Go further</h3><p>Sisters who read fluently often move on to {TAJ}, our {HIFZ} or {TAF}. Everything open to {WOM} is on one page.</p>"),
    (OLD_TZ, "Lessons are set in your own state's time, not ours. Mention your city on the booking form and we pair you with a teacher who is free at that hour."),
    ("Many Australian families use both. This comparison shows where a live one-to-one online Quran course helps most.",
     "Plenty of Australian families keep the local class and add online lessons. Here is what each one does best:"),
    (f"Start with {FT}, then choose a plan on our {FEESP}, shown in AUD.",
     f"Book {FT} first; if your child settles in, choose a plan in Australian dollars on our {FEESP}."),
]
F["australia"] = [
    f"In Australian dollars, Noorani Qaida, Quran reading (Nazra) and Tajweed cost A$60 a month for 2 days a week, A$80 for 4 days a week and A$80 for the weekend plan (Saturday and Sunday). Each class runs 25–30 minutes. Your first 2 classes are free, and Hifz and Tafseer prices sit in the {FEES}.",
    None, None,
    f"Yes, though only for women. Women in Australia, whatever their age, can learn to read the Quran, tidy up their Tajweed, memorise surahs or study translation and Tafseer with a female teacher. Adult men are not enrolled. Each lesson is private, so a beginner can start at alif with no pressure. See our {WOMEN}.",
    None,
    f"Fees are monthly and paid in advance; we send the payment details on WhatsApp after your {FREE2}. From Australia, most families use a bank transfer or Western Union, or have a relative in Pakistan pay by JazzCash, Easypaisa or bank transfer. Card and PayPal are not accepted yet. The fees in Australian dollars are on our {FP} page.",
    None,
    "Daylight saving in your state shifts the gap to Pakistan by an hour, and Queensland, the Northern Territory and Western Australia do not change at all. Send us a WhatsApp message before the change and we will confirm the new time with your teacher, or offer the closest slot she has free.",
    "Yes. Teachers explain in English, Urdu or Arabic, and children who grew up in Australia follow the English explanations without trouble. Recitation itself is always in Arabic.",
]

R["canada"] = [
    ("Quran Online Tarteel connects children and women across Canada with a female online Quran teacher for live one-to-one lessons. Classes run in your own time zone, from Vancouver to Halifax, and cover Noorani Qaida, Quran reading, Tajweed and Hifz. Boys and girls under 18 and adult women can join, and the first 2 classes are free.",
     "Online Quran classes in Canada with Quran Online Tarteel mean a female teacher, one student and a live lesson booked in your own time zone, from Vancouver and Calgary to Toronto, Montreal and Halifax. Boys and girls under 18 and adult women learn Noorani Qaida, Quran reading, Tajweed and Hifz, and the first 2 classes are free."),
    (f"Online Quran classes in Canada are live video lessons in which one student learns the Quran with one teacher over the internet. The student sees the Quran page on screen, listens, repeats and is corrected straight away, without leaving home. At {HOME}, every online Quran teacher is female and every class is one-to-one.",
     f"A live online Quran class in Canada is a video call with a purpose: the teacher and your child look at the same Quran page, the teacher recites, your child repeats, and every slip is caught while it is still fresh. Nobody drives anywhere. At {HOME}, the online Quran teacher is always a woman and the class always has one student."),
    ("Each 25 to 30 minute lesson starts with revision, moves on to a new part and ends with a short practice task. The teacher keeps notes, so every lesson picks up exactly where the last one ended.",
     "Lessons last 25 to 30 minutes: a few minutes of review, a new section, and a small task to practice before next time. Because the teacher logs every lesson, the next one starts exactly where this one stopped."),
    ("Boys and girls under 18 and adult women can join, from first letters to fluent recitation. We do not enroll adult men, which keeps every class comfortable for families and women.",
     "Students are boys and girls under 18 and women of any age, at any level from the alphabet up. Adult men are not enrolled, which keeps the classes comfortable for families and for women learning on their own."),
    ("Online Quran classes for kids in Canada are short, regular and fitted around school and activities. Most children follow this path, and the teacher places your child at the right stage after the free trial:",
     "For kids in Canada, the online Quran classes that work are short, frequent and built around school, sports and homework. Most children move along this path, and the free trial tells the teacher where to begin:"),
    (OLD_READ, f"<h3>Past the basics already?</h3><p>If you read fluently, keep going with {TAJ}, the {HIFZ} or {TAF}. Every option for {WOM} is listed in one place.</p>"),
    (OLD_TZ, "Your class is scheduled in your local time, wherever you are between the Pacific and the Atlantic. Tell us your city when booking and we find a teacher who is free at that hour."),
    ("Most of Canada changes clocks in March and November, while most of Saskatchewan does not. Either way, we reconfirm your class time on WhatsApp so it stays at the local time you chose.",
     "Clocks go forward in March and back in November in most provinces, but not in most of Saskatchewan. Whichever applies to you, we confirm your class time on WhatsApp so it stays at the local hour you picked."),
    (f"Every new student gets {FT}, so you can judge the teacher before choosing a plan. Our {FP} page explains how monthly plans work.",
     f"Your first {FT} cost nothing, which gives you time to judge the teacher before picking a plan. How the monthly plans work is set out on our {FP} page."),
]
F["canada"] = [
    f"For Noorani Qaida, Quran reading (Nazra) and Tajweed, the monthly fee in Canada is C$60 for 2 days a week, C$80 for 4 days a week and C$80 for the weekend plan (Saturday and Sunday). Lessons are 25–30 minutes long. Two free classes come first, so you pay nothing unless you continue. All other courses are in the {FEES}.",
    "Pacific, Mountain, Central, Eastern, Atlantic and Newfoundland time are all covered. Give us your city and preferred time when you book and we match a teacher to your schedule. Most provinces change clocks in March and November while most of Saskatchewan stays put, and we confirm your class time on WhatsApp whenever that matters.",
    None,
    f"Yes, for women only. Canadian women of every age can learn to read the Quran, improve Tajweed, memorize surahs or study translation and Tafseer with a female teacher. We do not enroll adult men. Every lesson is private, so a complete beginner can start from the alphabet at her own speed. See our {WOMEN}.",
    None,
    f"The fee is monthly, paid in advance, and the payment details arrive on WhatsApp after your {FREE2}. Families in Canada usually pay by bank transfer or Western Union, or ask a relative in Pakistan to pay by JazzCash, Easypaisa or bank transfer. Card and PayPal are not accepted right now. Fees in Canadian dollars are on our {FP} page.",
    None,
    "When daylight saving begins or ends, the gap between Canada and Pakistan moves by an hour. Send us a WhatsApp message before the change and we will confirm your class time with the teacher, or offer the closest time she has open.",
    "Our teachers explain in English, Urdu and Arabic, but not in French. Most children in Canada follow English explanations comfortably, and the Quran is always read in Arabic.",
]

R["usa"] = [
    ("Quran Online Tarteel gives children and women across the United States live one-to-one online Quran classes with a female teacher. Lessons run in your own US time zone, after school, in the evening or at weekends, and cover Noorani Qaida, Quran reading, Tajweed and Hifz. Boys and girls under 18 and adult women can join. Your first 2 classes are free.",
     "Online Quran classes in the USA from Quran Online Tarteel are live, one-to-one and always taught by a female teacher. American families book them in their own time zone, from New Jersey to California, after school, in the evening or on weekends, and work through Noorani Qaida, Quran reading, Tajweed and Hifz. Boys and girls under 18 and adult women can join, and the first 2 classes are free."),
    (f"Online Quran classes in the USA are live video lessons in which one student learns to read, recite or memorize the Quran with one teacher over the internet. The student sees the Mushaf page on screen, listens to the teacher, repeats and is corrected straight away. At {HOME}, every class is one-to-one, every teacher is female, and only children and women are enrolled.",
     f"An online Quran class in the USA is a live lesson on a laptop or tablet: the teacher and student share the same Mushaf page, the teacher recites, the student reads it back, and each mistake is corrected right then. At {HOME} there is one student per class, the teacher is always a woman, and only children and women are enrolled."),
    ("Each lesson is 25 to 30 minutes. The teacher starts by revising the last lesson, teaches a new part, listens to the student read it back and sets short practice for next time. Parents receive the class link and can sit beside their child.",
     "A lesson runs 25 to 30 minutes. It opens by checking the last lesson, adds something new, has the student read it until it is right, and ends with a short assignment. The class link goes to a parent, who is welcome to sit beside the child."),
    ("Boys and girls under 18 and adult women of any age can join, from complete beginners to fluent readers. We do not enroll adult men, which keeps every class comfortable for families and women.",
     "Our students are boys and girls under 18 and women of any age, whether they are starting from scratch or already reading well. Adult men are not enrolled, so classes stay comfortable for families and for women."),
    ("Online Quran classes for kids in the USA work best when they are short, regular and fit around the school day. Most children follow the path below, and the teacher places your child at the right stage after the free trial.",
     "For American kids, online Quran classes work best as short, steady lessons that fit around school, homework and practice. The path below is the usual one, and the free trial shows the teacher where your child should start."),
    ("We schedule every class in your local time. Tell us your city when you book and the teacher is matched to your time zone.",
     "From Eastern to Pacific, your class is set in the time on your own clock. Tell us your city when you book and we match a teacher who is free at that hour."),
    ("When US clocks change in March and November, we reconfirm your class time on WhatsApp so it stays at the local time you chose.",
     "Clocks in most of the US change in March and November; when they do, we check your class time with you on WhatsApp so it stays at the local hour you picked."),
    ("For many American Muslim parents, safety and comfort decide which academy they trust. These rules apply to every class.",
     "American Muslim parents tend to judge an academy on safety and comfort before anything else. These rules apply to every class:"),
    (f"Every new student gets {FT}, so you can judge the teacher and the lesson style first. Our {FP} page explains how monthly plans work.",
     f"Start with {FT} to see the teacher and the lesson style for yourself. Our {FP} page explains how the monthly plans work."),
]
F["usa"] = [
    f"For Noorani Qaida, Quran reading (Nazra) and Tajweed, you pay $40 a month for 2 days a week, $60 for 4 days a week, or $60 for the weekend plan (Saturday and Sunday). Classes are 25–30 minutes. The first 2 classes are free, so there is no charge until you choose to continue. Hifz and Tafseer prices are in the {FEES}.",
    None,
    f"Yes, but for women only. American women of any age can learn to read the Quran, improve Tajweed, memorize surahs or study translation and Tafseer with a female teacher. Adult men are not enrolled. Lessons are private and one-to-one, so a total beginner can start with the Arabic letters and never feel rushed. See our {WOMEN}.",
    "Every US time zone: Eastern, Central, Mountain, Pacific, Alaska and Hawaii. Share your city and the times you prefer when you book, and we match a teacher to your local schedule. When clocks change in March and November, we confirm your class time on WhatsApp so it stays at your chosen local time.",
    None,
    f"Fees are paid monthly in advance, and we send the payment details on WhatsApp after your {FREE2}. From the USA, families usually pay by bank transfer or Western Union, or a relative in Pakistan pays through JazzCash, Easypaisa or bank transfer. We cannot take card or PayPal payments at the moment. The dollar fees are on our {FP} page.",
    None,
    "Daylight saving shifts the gap between the US and Pakistan by an hour. Drop us a WhatsApp message before the change and we will confirm your class time with the teacher, and if that exact time is taken, offer the closest time she is free.",
    "Yes. Teachers explain in English, Urdu and Arabic, so children raised in America follow every lesson in English with ease. The Quran itself is always recited in Arabic.",
]
