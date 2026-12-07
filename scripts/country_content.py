"""Country-specific content for the 9 country pages that were mostly shared text.
Used by country_unique.py. Plain facts only: time zones, weekends, cities, school routines.
No numbers about students, reviews or results."""

L = lambda h, t: f'<a href="../{h}" class="in-link">{t}</a>'

C = {}

# ------------------------------------------------------------------ UAE (UTC+4, Sat-Sun weekend, Friday half day)
C["uae"] = dict(
    how=[
        ("p", f"An online Quran class in the UAE is a live video lesson: your child or you on one side, a {L('female-quran-teachers/', 'female Quran teacher')} on the other, and the Quran page open on both screens. The teacher listens to every letter, corrects mistakes the moment they happen and gives a short task to practise before the next class."),
        ("From Dubai to Al Ain, the same teacher", "Families in Dubai, Sharjah, Ajman, Abu Dhabi and Al Ain can all join the same way. Nobody sits in Sheikh Zayed Road traffic or the Dubai to Sharjah rush to reach a Quran centre, and siblings in different emirates of the same family can share one teacher."),
        ("Built around the UAE week", "School in the UAE runs Monday to Friday with a short Friday, and the weekend is Saturday and Sunday. Most families book weekday lessons after school and use Saturday or Sunday morning for a longer lesson or a catch-up class."),
        ("Who can join", "Boys and girls under 18 and adult women, from complete beginners to students polishing their recitation. We do not enrol adult men, so every class stays comfortable for children and women."),
    ],
    kids=[
        ("Arabic at school, Quran at home", "Muslim pupils in UAE schools study Arabic and Islamic Education, so many children already know the letters but read the Quran slowly. The teacher builds on what school teaches and focuses on fluent, correct recitation."),
        ("Short Friday, easy lesson", "Because Friday is a shorter school day in the UAE, a Friday afternoon lesson after Jumuah works well for many children who are too tired on long weekdays."),
        ("Summer in Pakistan, classes continue", "Many families spend the long summer holiday in Pakistan or travel abroad. Lessons continue from wherever you are, and we move the class time to your new time zone for the summer."),
        ("Siblings back to back", "Two or three children can be booked one after another with the same teacher, so the evening routine at home stays simple."),
    ],
    women=f"Many mothers in the UAE learn while the children are at school, between the morning school run and pick-up. Working women in Dubai and Abu Dhabi usually choose a late evening slot after the commute. Every class is private and one-to-one with a female teacher, and you can start with the Qaida even if you have never read Arabic before.",
    women_cards=[
        ("Morning slots while children are at school", "Book a quiet morning lesson in UAE time and learn without anyone listening. Many sisters use this hour for Tajweed or memorising short surahs."),
        ("Evening slots after work", f"If you work in an office, a 9 pm UAE lesson is still a sensible hour for your teacher in Pakistan. See all options on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="The UAE uses Gulf Standard Time (GST, UTC+4) all year. Pakistan is one hour ahead, so almost every UAE hour is a normal working hour for our teachers. These are the slots UAE families book most:",
    times=[("8:30 am", "9:30 am", "Mothers after the school run"), ("3:30 pm", "4:30 pm", "Children straight after school"), ("5:00 pm", "6:00 pm", "Children after activities"), ("7:30 pm", "8:30 pm", "Older children, working women"), ("Saturday 10:00 am", "Saturday 11:00 am", "Longer weekend lessons")],
    tz_note="The UAE does not change its clocks, so a booked time stays the same all year. In Ramadan, school hours are shorter in the UAE and many families move lessons to after Iftar or before Taraweeh.",
    tips=[
        ("Weekend", "Saturday and Sunday, with a short school day on Friday."),
        ("Ramadan", "Lessons can move after Iftar; tell your teacher a week before Ramadan."),
        ("Language", "Teachers explain in English, Urdu or Arabic, whichever your child understands best."),
        ("Payment", "Monthly in advance after the 2 free classes; details are shared on WhatsApp."),
    ],
    compare_intro="Many families in the UAE first try a Quran centre near home. This is how live one-to-one online lessons compare:",
    compare=[("Teacher", "Always a female teacher", "Depends on the centre"), ("Getting there", "No driving between emirates", "Drive, park and wait"), ("Timing", "Fitted around school and work", "Fixed centre timings"), ("Attention", "One student, one teacher", "Usually a group"), ("If you move emirate", "Nothing changes", "Find a new centre")],
    why=("For most UAE parents, three things matter most: a female teacher, a time that fits the school week, and seeing real progress at home. These rules apply to every class.",
         [("A teacher who stays with your family", "Expat life in the UAE often means moving flats, schools or even countries. Your child keeps the same teacher through every move."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then choose a plan on our {L('fees/', 'fees page')}, shown in AED.")]),
)

# ------------------------------------------------------------------ Saudi Arabia (UTC+3, Fri-Sat weekend)
C["saudi-arabia"] = dict(
    how=[
        ("p", f"Online Quran classes in Saudi Arabia are live one-to-one video lessons with a {L('female-quran-teachers/', 'female Quran teacher')}. The teacher and student look at the same Quran page, the student reads, and every mistake in a letter or a rule is corrected on the spot."),
        ("For families in every city of the Kingdom", "Families can join from Riyadh, Jeddah, Dammam and Al Khobar, from Makkah and Madinah, and from smaller cities where a female teacher who explains in English or Urdu is hard to find. The lesson is the same wherever you live."),
        ("Next to the masjid halaqah, not instead of it", "Many children in Saudi Arabia attend Quran halaqat at the masjid. Online lessons add one-to-one correction and a female teacher at home, and many parents use them to revise what the halaqah sets."),
        ("Who can join", "Boys and girls under 18 and adult women, from first letters to Hifz revision. We do not enrol adult men."),
    ],
    kids=[
        ("Built around the Saudi school week", "School runs Sunday to Thursday and the weekend is Friday and Saturday. Families usually book two or three weekday lessons after school and keep Friday free for Jumuah and family."),
        ("For children in Arabic and international schools", "Children in Saudi schools study Quran as a subject but often need extra help with Tajweed; children in international schools often need the basics explained in English or Urdu. The teacher adjusts to both."),
        ("Hifz that matches the halaqah", "If your child memorises at the masjid, tell the teacher which surah they are on and she will revise the same pages, so home and halaqah work together."),
        ("Classes continue on Umrah trips and holidays", "If you travel inside the Kingdom or go home to Pakistan for the summer, lessons continue from your phone at an adjusted time."),
    ],
    women="For sisters in Saudi Arabia, an online class means learning at home with a woman teacher and no need for a driver or a pick-up. Many mothers learn in the late morning while children are at school; others prefer the quiet hour after Isha.",
    women_cards=[
        ("No driver, no waiting", "There is nowhere to go, so the lesson fits between household routines. You need only a phone or laptop and headphones."),
        ("Preparing for Hajj, Umrah and Ramadan", f"Many sisters ask for duas of Umrah and Hajj or a Ramadan recitation plan. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="Saudi Arabia uses Arabia Standard Time (AST, UTC+3) all year. Pakistan is two hours ahead, so afternoon and evening Saudi times are normal teaching hours for our teachers. Popular slots:",
    times=[("10:00 am", "12:00 pm", "Mothers while children are at school"), ("3:30 pm", "5:30 pm", "Children after school"), ("5:00 pm", "7:00 pm", "Children after Asr"), ("8:00 pm", "10:00 pm", "Older children, working women"), ("Saturday 11:00 am", "Saturday 1:00 pm", "Longer weekend lessons")],
    tz_note="Saudi Arabia does not change its clocks. In Ramadan, school days are shorter and many families move lessons to after Taraweeh or before Suhoor-time sleep; tell your teacher a week ahead.",
    tips=[
        ("Weekend", "Friday and Saturday; most lessons run Sunday to Thursday."),
        ("Halaqah", "Share your child's halaqah surah so home revision matches."),
        ("Language", "English, Urdu or Arabic explanations, chosen at booking."),
        ("Payment", "Monthly in advance after the 2 free classes, in SAR on our fees page."),
    ],
    compare_intro="Masjid halaqat and Quran centres are a blessing in Saudi Arabia. This is where one-to-one online lessons add something different:",
    compare=[("Teacher", "Always a female teacher", "Often a male teacher for boys"), ("Correction", "Every line heard one-to-one", "Shared among the circle"), ("Language", "English, Urdu or Arabic", "Usually Arabic only"), ("Travel", "None, learn at home", "Drive to the masjid or centre"), ("Schedule", "Times you choose", "Fixed halaqah times")],
    why=("Most parents in Saudi Arabia look for three things: a female teacher, explanations their child understands, and steady progress they can hear at home. Every class follows these rules.",
         [("Clear explanations for expat children", "Children who grew up speaking English or Urdu often struggle in an Arabic-only circle. Our teachers explain each rule in the language your child knows best."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then pick a plan on our {L('fees/', 'fees page')}, shown in SAR.")]),
)

# ------------------------------------------------------------------ Qatar (UTC+3, Fri-Sat)
C["qatar"] = dict(
    how=[
        ("p", f"Online Quran classes in Qatar are live lessons on a phone, tablet or laptop with a {L('female-quran-teachers/', 'female Quran teacher')}. Your child reads from the Quran page on screen, the teacher listens line by line, and correction happens straight away instead of at the end of a group session."),
        ("From Doha to Al Khor", "Families can join from West Bay, Al Sadd, Al Rayyan, Al Wakrah, Lusail, Umm Salal and Al Khor. There is no drive through Doha traffic to a centre, and lessons carry on in the summer months when nobody wants to be outside."),
        ("Fits around Qatar's school week", "Schools in Qatar run Sunday to Thursday and the weekend is Friday and Saturday. A weekday lesson after school and a longer Saturday lesson is the routine many families choose."),
        ("Who can join", "Boys and girls under 18 and adult women, at any level. We do not enrol adult men."),
    ],
    kids=[
        ("Building on school Arabic", "Muslim children in Qatar learn Arabic and Islamic studies at school, so they often recognise the letters. Our teacher turns that into fluent, correct Quran reading."),
        ("Saturday for longer lessons", "Saturday is a school-free day in Qatar, so it is a good day for a longer lesson or extra Hifz revision."),
        ("The same teacher after a move", "If your family moves back to Pakistan or on to another country, your child keeps the same teacher and the same lesson plan."),
        ("Parents can listen in", "Sit beside your child during any lesson; the class link always comes to the parent."),
    ],
    women="Sisters in Qatar often learn in the late morning while children are at school, or late in the evening when the house is quiet. Lessons are private and one-to-one, with a woman teacher only.",
    women_cards=[
        ("Start from the letters", "If you never learned to read Arabic, you begin with the Qaida at your own pace, with nobody else in the class."),
        ("Tajweed and Hifz for busy sisters", f"Short, regular lessons help you finish Juz Amma or fix Tajweed habits. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="Qatar uses Arabia Standard Time (AST, UTC+3) all year. Pakistan is two hours ahead of Doha, so these common Qatar times are normal teaching hours:",
    times=[("10:00 am", "12:00 pm", "Mothers while children are at school"), ("3:00 pm", "5:00 pm", "Children after school"), ("5:30 pm", "7:30 pm", "Children after activities"), ("8:00 pm", "10:00 pm", "Working women, older students"), ("Saturday 10:00 am", "Saturday 12:00 pm", "Longer weekend lessons")],
    tz_note="Qatar does not change its clocks, so your class time stays the same through the year. In Ramadan, shorter school hours mean many families move lessons to after Iftar.",
    tips=[
        ("Weekend", "Friday and Saturday; Saturday is popular for longer lessons."),
        ("Summer", "Classes continue indoors or from Pakistan during the summer holidays."),
        ("Language", "English, Urdu or Arabic, chosen when you book."),
        ("Payment", "Monthly in advance after the 2 free classes, in QAR on our fees page."),
    ],
    compare_intro="Many families in Doha have tried a Quran centre or masjid class. Here is how one-to-one online lessons compare:",
    compare=[("Teacher", "Always a female teacher", "Depends on the centre"), ("Travel", "None, even in summer heat", "Drive across Doha and wait"), ("Attention", "One student, one teacher", "Usually a group"), ("Schedule", "Times you choose", "Fixed timings"), ("Moving abroad", "Same teacher continues", "Start again elsewhere")],
    why=("For parents in Qatar, the deciding points are usually safety, a female teacher and a routine that survives busy school terms. These rules apply to every lesson.",
         [("A routine that lasts", "The same teacher, the same days and the same time each week, which is what makes Quran reading stick."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then choose a plan on our {L('fees/', 'fees page')}, shown in QAR.")]),
)

# ------------------------------------------------------------------ Kuwait (UTC+3, Fri-Sat)
C["kuwait"] = dict(
    how=[
        ("p", f"Online Quran classes in Kuwait are live one-to-one lessons over video with a {L('female-quran-teachers/', 'female Quran teacher')}. The student reads, the teacher listens to every letter, and mistakes are fixed while they are still fresh."),
        ("Salmiya, Farwaniya, Jahra or Fahaheel", "Families can join from Kuwait City, Hawalli, Salmiya, Farwaniya, Jahra, Ahmadi, Mangaf and Fahaheel. Nobody has to drive the Fifth Ring Road at rush hour to reach a Quran class."),
        ("A cool, indoor routine", "Kuwait summers are extremely hot and children spend most of the day indoors. A daily online Quran lesson gives the long summer holiday a calm, useful routine."),
        ("Who can join", "Boys and girls under 18 and adult women, from beginners to Hifz students. We do not enrol adult men."),
    ],
    kids=[
        ("After school, Sunday to Thursday", "School in Kuwait runs Sunday to Thursday and the weekend is Friday and Saturday. Most children take two to four short weekday lessons after school."),
        ("Summer Hifz plan", "Many parents use the summer break for a daily Juz Amma or Hifz plan, then go back to fewer lessons when school starts again."),
        ("Arabic, Urdu or English", "Children from Kuwaiti, Pakistani, Indian and other families are taught in the language they understand best, while the Quran is always read in Arabic."),
        ("Parents stay in control", "The link is sent to the parent, parents may sit in, and the teacher sends short WhatsApp updates."),
    ],
    women="Sisters in Kuwait often learn while children are at school or in the evening after the house settles. Every lesson is private, one-to-one and taught by a woman.",
    women_cards=[
        ("Learn without leaving home", "No driving, no waiting room. You need a phone or laptop and a quiet corner."),
        ("Read, correct or memorise", f"Start with the Qaida, fix Tajweed or memorise surahs. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="Kuwait uses Arabia Standard Time (AST, UTC+3) all year. Pakistan is two hours ahead, so these Kuwait times fall in normal teaching hours:",
    times=[("9:30 am", "11:30 am", "Mothers while children are at school"), ("3:30 pm", "5:30 pm", "Children after school"), ("5:00 pm", "7:00 pm", "Children after activities"), ("8:30 pm", "10:30 pm", "Working women, older students"), ("Saturday 10:00 am", "Saturday 12:00 pm", "Weekend lessons")],
    tz_note="Kuwait does not change its clocks. During the summer holidays many families switch to a daily morning lesson; in Ramadan, lessons usually move to after Iftar.",
    tips=[
        ("Weekend", "Friday and Saturday; lessons usually run Sunday to Thursday."),
        ("Summer", "A daily lesson makes good use of the long indoor summer."),
        ("Language", "English, Urdu or Arabic explanations."),
        ("Payment", "Monthly in advance after the 2 free classes, in KWD on our fees page."),
    ],
    compare_intro="Families in Kuwait often compare online lessons with a local Quran centre:",
    compare=[("Teacher", "Always a female teacher", "Depends on the centre"), ("Travel", "None, learn at home", "Drive in traffic and heat"), ("Attention", "One student, one teacher", "Usually a group"), ("Summer", "Daily lessons possible", "Centre may close or shorten hours"), ("Schedule", "Times you choose", "Fixed timings")],
    why=("Parents in Kuwait want a safe, steady routine with a woman teacher. These rules apply to every class.",
         [("Progress you can hear", "Ask your child to read to you after each week; the teacher also shares what was covered and what to practise."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then pick a plan on our {L('fees/', 'fees page')}, shown in KWD.")]),
)

# ------------------------------------------------------------------ Oman (UTC+4, Fri-Sat)
C["oman"] = dict(
    how=[
        ("p", f"Online Quran classes in Oman are live video lessons with a {L('female-quran-teachers/', 'female Quran teacher')}, one student at a time. The teacher hears every word, corrects pronunciation immediately and sets a small task for the next lesson."),
        ("Muscat, Sohar, Nizwa or Salalah", "Families can join from Muscat, Seeb, Bawshar, Sohar, Nizwa, Sur and Salalah. Outside Muscat, a female teacher who explains in English or Urdu can be hard to find nearby; online, it makes no difference where you live."),
        ("One hour behind Pakistan", "Oman is only one hour behind Pakistan, so morning, afternoon and evening lessons in Oman are all normal hours for our teachers."),
        ("Who can join", "Boys and girls under 18 and adult women, at any level. We do not enrol adult men."),
    ],
    kids=[
        ("Sunday to Thursday after school", "Oman's school week runs Sunday to Thursday, with Friday and Saturday off. Short weekday lessons after school are the most popular choice."),
        ("Khareef and holiday travel", "If you travel to Salalah in the khareef season or home to Pakistan in summer, lessons continue from your phone at the same or a shifted time."),
        ("Help for slow readers", "Children who learn Arabic at school but read the Quran slowly get line-by-line practice until reading becomes smooth."),
        ("Parents can sit in", "The class link goes to the parent and you are welcome to listen to any lesson."),
    ],
    women="Sisters in Oman often choose a late-morning lesson while children are at school, or a quiet evening slot. Every class is private, one-to-one and with a woman teacher.",
    women_cards=[
        ("Begin at your own pace", "Never learned to read Arabic? Start with the Qaida, with no group to keep up with."),
        ("Tajweed, Hifz and Tafseer", f"Fluent readers move on to Tajweed, Hifz or understanding the meaning. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="Oman uses Gulf Standard Time (GST, UTC+4) all year. Pakistan is one hour ahead, which makes almost any Oman time easy to book. Popular slots:",
    times=[("9:00 am", "10:00 am", "Mothers while children are at school"), ("3:00 pm", "4:00 pm", "Children after school"), ("5:00 pm", "6:00 pm", "Children after activities"), ("8:00 pm", "9:00 pm", "Working women, older students"), ("Saturday 10:00 am", "Saturday 11:00 am", "Weekend lessons")],
    tz_note="Oman does not change its clocks, so your class time stays the same all year. In Ramadan, school hours are shorter and lessons usually move to after Iftar.",
    tips=[
        ("Weekend", "Friday and Saturday; lessons usually run Sunday to Thursday."),
        ("Time difference", "Only one hour behind Pakistan."),
        ("Language", "English, Urdu or Arabic explanations."),
        ("Payment", "Monthly in advance after the 2 free classes, in OMR on our fees page."),
    ],
    compare_intro="Here is how one-to-one online lessons compare with a local Quran class in Oman:",
    compare=[("Teacher", "Always a female teacher", "Depends on the class"), ("Location", "Same lesson in any town", "Only where a class exists"), ("Attention", "One student, one teacher", "Usually a group"), ("Language", "English, Urdu or Arabic", "Usually Arabic"), ("Schedule", "Times you choose", "Fixed timings")],
    why=("Families in Oman, especially outside Muscat, often look online because a female teacher, clear explanations and fixed weekly times are hard to find locally. Every class follows these rules.",
         [("Same quality in every town", "A family in Nizwa or Salalah gets exactly the same teacher and lesson as a family in Muscat."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then pick a plan on our {L('fees/', 'fees page')}, shown in OMR.")]),
)

# ------------------------------------------------------------------ Bahrain (UTC+3, Fri-Sat)
C["bahrain"] = dict(
    how=[
        ("p", f"Online Quran classes in Bahrain are live one-to-one lessons with a {L('female-quran-teachers/', 'female Quran teacher')}, on a phone, tablet or laptop. Your child reads, the teacher listens closely, and every mistake is corrected straight away."),
        ("Manama, Muharraq, Riffa and beyond", "Families can join from Manama, Juffair, Muharraq, Riffa, Isa Town, Hamad Town and Saar. It is a small island, but evening traffic still makes a daily drive to a Quran centre hard work."),
        ("Weekend trips over the Causeway", "Many families in Bahrain spend weekends across the King Fahd Causeway in Saudi Arabia. Online lessons can be taken from wherever you are, or moved to another day that week."),
        ("Who can join", "Boys and girls under 18 and adult women, from beginners to Hifz. We do not enrol adult men."),
    ],
    kids=[
        ("Sunday to Thursday routine", "School in Bahrain runs Sunday to Thursday, and the weekend is Friday and Saturday. Two or three short lessons after school build reading steadily."),
        ("For local, Pakistani and Indian families", "Teachers explain in Arabic, Urdu or English, so children from any background understand each rule."),
        ("Holidays without a break", "Travelling home or abroad in the summer? The same teacher continues online at an adjusted time."),
        ("Parents always informed", "The class link comes to the parent, and the teacher shares short WhatsApp updates after lessons."),
    ],
    women="Sisters in Bahrain often learn in the late morning or after Isha. Lessons are private and one-to-one, with a woman teacher only.",
    women_cards=[
        ("Start from zero", "Begin with the Qaida and learn the letters at your own pace."),
        ("Improve or memorise", f"Fix Tajweed, memorise Juz Amma or study the meaning. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="Bahrain uses Arabia Standard Time (AST, UTC+3) all year. Pakistan is two hours ahead of Manama. Popular Bahrain slots and the matching Pakistan time:",
    times=[("10:00 am", "12:00 pm", "Mothers while children are at school"), ("3:30 pm", "5:30 pm", "Children after school"), ("5:00 pm", "7:00 pm", "Children after activities"), ("8:00 pm", "10:00 pm", "Working women, older students"), ("Thursday 6:00 pm", "Thursday 8:00 pm", "Before a weekend away")],
    tz_note="Bahrain does not change its clocks. If you travel over the weekend, tell the teacher and the lesson can move to Thursday evening or Sunday.",
    tips=[
        ("Weekend", "Friday and Saturday; many families travel, so weekday lessons are easiest."),
        ("Ramadan", "Lessons usually move to after Iftar; tell your teacher in advance."),
        ("Language", "English, Urdu or Arabic explanations."),
        ("Payment", "Monthly in advance after the 2 free classes, in BHD on our fees page."),
    ],
    compare_intro="How one-to-one online lessons compare with a local Quran centre in Bahrain:",
    compare=[("Teacher", "Always a female teacher", "Depends on the centre"), ("Weekend travel", "Lesson moves with you", "Missed if you are away"), ("Attention", "One student, one teacher", "Usually a group"), ("Language", "English, Urdu or Arabic", "Depends on the centre"), ("Schedule", "Times you choose", "Fixed timings")],
    why=("Parents in Bahrain want a woman teacher, flexible days for weekend travel and progress they can hear. These rules apply to every class.",
         [("Flexible around family life", "Busy weekends, school events and travel are part of life in Bahrain; lessons can be rescheduled within the week with notice."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then choose a plan on our {L('fees/', 'fees page')}, shown in BHD.")]),
)

# ------------------------------------------------------------------ South Africa (UTC+2, no DST)
C["south-africa"] = dict(
    how=[
        ("p", f"Online Quran classes in South Africa are live one-to-one video lessons with a {L('female-quran-teachers/', 'female Quran teacher')}. The student reads from the Quran on screen, the teacher listens to every letter and corrects it at once, and a short practice task is set for the next lesson."),
        ("Johannesburg, Cape Town, Durban and beyond", "Families can join from Johannesburg, Pretoria, Cape Town, Durban, Gqeberha and smaller towns. In some towns there is no female teacher nearby; online, the same teacher is available everywhere."),
        ("Alongside madressa, not instead of it", "Many South African children go to madressa in the afternoon. Online lessons give extra one-to-one time for Tajweed or Hifz revision, or replace madressa where none is close."),
        ("Who can join", "Boys and girls under 18 and adult women. We do not enrol adult men."),
    ],
    kids=[
        ("After school and after madressa", "School usually finishes early in the afternoon, so many children take a lesson after madressa or in the early evening."),
        ("Explained in English", "Most children in South Africa are taught in English, and the teacher explains every rule clearly in English while the Quran is read in Arabic."),
        ("Hifz revision at home", "If your child memorises at madressa or a Hifz class, the teacher revises the same pages so nothing is forgotten."),
        ("If the power goes off", "If there is a power or internet cut at your home, message the teacher on WhatsApp and the lesson is moved to another time."),
    ],
    women="Sisters in South Africa often learn in the morning after the school run, or in the evening when children are asleep. Every class is private and one-to-one with a woman teacher, explained in English.",
    women_cards=[
        ("From the first letters", "Start with the Qaida if you never learned, or did not finish, as a child."),
        ("Tajweed, Hifz and meaning", f"Improve recitation, memorise or study Tafseer. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="South Africa uses South African Standard Time (SAST, UTC+2) all year. Pakistan is three hours ahead, so South African mornings, afternoons and early evenings are all normal teaching hours. Popular slots:",
    times=[("9:00 am", "12:00 pm", "Mothers after the school run"), ("3:00 pm", "6:00 pm", "Children after school"), ("4:30 pm", "7:30 pm", "Children after madressa"), ("6:30 pm", "9:30 pm", "Older children, working women"), ("Saturday 9:00 am", "Saturday 12:00 pm", "Weekend lessons")],
    tz_note="South Africa does not change its clocks, so your class time stays the same all year. The weekend is Saturday and Sunday.",
    tips=[
        ("Weekend", "Saturday and Sunday; Saturday mornings are popular."),
        ("Madressa", "Share your child's madressa level so lessons build on it."),
        ("Language", "Explanations in English; Urdu or Arabic if you prefer."),
        ("Payment", "Monthly in advance after the 2 free classes, in ZAR on our fees page."),
    ],
    compare_intro="Madressa is a strong tradition in South Africa. This is where one-to-one online lessons help most:",
    compare=[("Teacher", "Always a female teacher", "Depends on the madressa"), ("Attention", "Every line heard one-to-one", "Shared with the class"), ("Location", "Same lesson in any town", "Only where a madressa is close"), ("Pace", "Set for your child", "Set for the class"), ("Schedule", "Times you choose", "Fixed afternoon timings")],
    why=("South African parents want a woman teacher, clear English explanations and real progress in reading. Every class follows these rules.",
         [("Works with your madressa", "Online lessons can support what your child learns at madressa, or give a full Quran education where there is none nearby."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then pick a plan on our {L('fees/', 'fees page')}, shown in ZAR.")]),
)

# ------------------------------------------------------------------ Ireland (GMT winter / IST summer)
C["ireland"] = dict(
    how=[
        ("p", f"Online Quran classes in Ireland are live one-to-one lessons on video with a {L('female-quran-teachers/', 'female Quran teacher')}. Your child reads, the teacher listens to each letter and corrects it straight away, and a short practice task is set before the next class."),
        ("Dublin, Cork, Galway, Limerick and rural towns", "Families can join from Dublin, Cork, Galway, Limerick, Waterford and smaller towns. Outside the big cities a mosque class can be a long drive away, and a female Quran teacher even harder to find."),
        ("After school and after homework", "Irish primary schools finish in the early afternoon, so a lesson after homework and before dinner works for most children."),
        ("Who can join", "Boys and girls under 18 and adult women. We do not enrol adult men."),
    ],
    kids=[
        ("Alongside weekend mosque classes", "Many children in Ireland attend a weekend class at the mosque. One or two online lessons in the week add the one-to-one correction a busy class cannot."),
        ("Explained in English", "Children growing up in Ireland are taught in clear English, while the Quran is always read in Arabic."),
        ("Classes in the school holidays", "Midterm breaks and the long summer holiday are a good time to add extra lessons or start a Juz Amma plan."),
        ("Parents in control", "The class link always goes to the parent, and you can sit in on any lesson."),
    ],
    women="Sisters in Ireland often book an evening lesson after work or a morning lesson while children are at school. Every class is private and one-to-one, with a woman teacher.",
    women_cards=[
        ("Never learned as a child?", "Start with the Qaida and learn the letters at your own pace, with nobody watching."),
        ("Grow from reading to Tajweed", f"Fix your Tajweed, memorise surahs or study the meaning. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="Ireland uses Greenwich Mean Time (GMT, UTC+0) in winter and Irish Standard Time (IST, UTC+1) in summer. Pakistan is five hours ahead in winter and four hours ahead in summer. Winter times shown:",
    times=[("9:30 am", "2:30 pm", "Mothers while children are at school"), ("3:30 pm", "8:30 pm", "Children after school"), ("4:30 pm", "9:30 pm", "Children after homework"), ("6:00 pm", "11:00 pm", "Older children, working women"), ("Saturday 10:00 am", "Saturday 3:00 pm", "Weekend lessons")],
    tz_note="Irish clocks change on the last Sunday of March and the last Sunday of October, while Pakistan does not change its clocks. We keep your class at the same Irish time when the clocks change.",
    tips=[
        ("Weekend", "Saturday and Sunday; Saturday morning is popular."),
        ("Clock change", "Your Irish class time stays the same after the March and October changes."),
        ("Language", "Explanations in English; Urdu or Arabic if you prefer."),
        ("Payment", "Monthly in advance after the 2 free classes, in EUR on our fees page."),
    ],
    compare_intro="Many families in Ireland use a weekend mosque class. This is how one-to-one online lessons compare:",
    compare=[("Teacher", "Always a female teacher", "Depends on the mosque"), ("Distance", "None, learn at home", "Can be a long drive outside cities"), ("Attention", "One student, one teacher", "Usually a large class"), ("Days", "Weekdays or weekends", "Usually weekends only"), ("Pace", "Set for each student", "Set for the class")],
    why=("Most Irish parents want a woman teacher, clear English and weekday lessons that do not depend on a long drive. Every class follows these rules.",
         [("A teacher wherever you live in Ireland", "A family in a small town gets the same teacher and lessons as a family in Dublin."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then pick a plan on our {L('fees/', 'fees page')}, shown in EUR.")]),
)

# ------------------------------------------------------------------ New Zealand (NZST UTC+12 / NZDT UTC+13)
C["new-zealand"] = dict(
    how=[
        ("p", f"Online Quran classes in New Zealand are live one-to-one lessons with a {L('female-quran-teachers/', 'female Quran teacher')} over video. Your child reads from the Quran on screen, and the teacher corrects every letter and rule as it happens."),
        ("Auckland, Wellington, Christchurch, Hamilton and smaller towns", "Families can join from Auckland, Wellington, Christchurch, Hamilton, Dunedin and Palmerston North. In many towns the nearest mosque class is far away, and online lessons make that distance disappear."),
        ("Your evening is our morning", "New Zealand is many hours ahead of Pakistan, so your after-school and evening times fall in our teachers' morning. That makes weekday lessons in New Zealand easy to book."),
        ("Who can join", "Boys and girls under 18 and adult women. We do not enrol adult men."),
    ],
    kids=[
        ("Around the four school terms", "The New Zealand school year runs from about February to December in four terms. Many families add extra lessons in the term breaks and the long summer holiday over December and January."),
        ("Explained in English", "Children are taught in clear English while the Quran is always read in Arabic."),
        ("Alongside weekend madrasa", "If your child goes to a weekend class at the mosque, weekday online lessons give one-to-one correction in between."),
        ("Parents in control", "The class link goes to the parent, and you can sit in on any lesson."),
    ],
    women="Sisters in New Zealand often learn in the evening after the children are in bed. Because that is morning in Pakistan, there is a wide choice of times with a female teacher.",
    women_cards=[
        ("Start from the letters", "Begin with the Qaida and read the Quran yourself, at your own pace."),
        ("Tajweed, Hifz and meaning", f"Improve your recitation, memorise or study Tafseer. See every option on our {L('online-quran-classes-for-women/', 'online Quran classes for women')} page."),
    ],
    tz_intro="New Zealand uses NZDT (UTC+13) from late September to early April and NZST (UTC+12) for the rest of the year. Pakistan is eight hours behind in summer and seven hours behind in winter. Summer times shown:",
    times=[("3:30 pm", "7:30 am", "Children after school"), ("4:30 pm", "8:30 am", "Children after activities"), ("6:00 pm", "10:00 am", "Older children"), ("8:00 pm", "12:00 pm", "Mothers and working women"), ("Saturday 4:00 pm", "Saturday 8:00 am", "Weekend lessons")],
    tz_note="Weekend mornings in New Zealand fall in the middle of the night in Pakistan, so weekend lessons are booked in the New Zealand afternoon or evening. When New Zealand clocks change, we keep your class at the same New Zealand time.",
    tips=[
        ("Weekend", "Saturday and Sunday; book weekend lessons in the afternoon."),
        ("Clock change", "NZ clocks change in September and April; your NZ time stays the same."),
        ("Language", "Explanations in English; Urdu or Arabic if you prefer."),
        ("Payment", "Monthly in advance after the 2 free classes, in NZD on our fees page."),
    ],
    compare_intro="Mosque classes in New Zealand are often on weekends and far from home. This is how one-to-one online lessons compare:",
    compare=[("Teacher", "Always a female teacher", "Depends on the mosque"), ("Distance", "None, learn at home", "Often a long drive"), ("Days", "Weekdays or weekends", "Usually weekends only"), ("Attention", "One student, one teacher", "Usually a group"), ("Pace", "Set for each student", "Set for the class")],
    why=("Families in New Zealand want a woman teacher, clear English explanations and weekday lessons that do not depend on living near a mosque. Every class follows these rules.",
         [("Evening lessons, every weekday", "Because your evening is Pakistan's morning, there are plenty of weekday slots to choose from."),
          ("Try 2 classes first", f"Start with {L('free-trial/', '2 free trial classes')}, then pick a plan on our {L('fees/', 'fees page')}, shown in NZD.")]),
)
