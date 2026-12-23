"""Deep, page-specific teaching content for service pages (part B)."""
from service_content_a import _QD, fix, AR

C = {}

C["online-hifz-program"] = [
    dict(
        eyebrow="The Method",
        h2="Sabaq, Sabqi and Manzil: How Our Online Hifz Classes Keep Memorisation Strong",
        intro="Traditional Hifz rests on three parts, and every class includes all three. New lines are only half the work. Revision is what keeps them.",
        table=(["Part", "What it means", "Typical amount", "How it is checked"], [
            ["Sabaq", "The new lesson memorised today", "3 to 5 lines for beginners, rising to half a page or a page for confident students", "Recited to the teacher from memory at the start of class"],
            ["Sabqi", "Recent lessons, roughly the last week or two, or the current juz", "A few pages, depending on the student", "Recited every class so new lines settle before moving on"],
            ["Manzil", "Everything memorised before that", "A fixed portion each day, so all of it is covered in a regular cycle", "Heard in class in turns, and in the student's own salah"],
        ]),
        note="If sabqi or manzil start to slip, the teacher lowers the new lesson for a while. Strong revision always comes before speed.",
    ),
    dict(
        eyebrow="A Day of Hifz",
        h2="A Sample Daily Hifz Routine Alongside School",
        intro="Most of our Hifz students memorise part time. This is the routine many families follow on a school day. The exact times change with each family.",
        table=(["When", "What to do"], [
            ["After Fajr", "Read the new lesson from the mushaf 10 to 20 times, slowly, until it flows. Minds are fresh and the house is quiet."],
            ["Before or after school", "Recite the new lesson from memory once to a parent, then the day's manzil portion."],
            ["Online class", "Recite sabaq and sabqi to the teacher, get corrections and the next lesson."],
            ["In salah", "Recite the newest lines in sunnah prayers. It is revision that does not feel like revision."],
            ["Before sleep", "Read or listen to tomorrow's lines a few times, so they feel familiar by morning."],
        ]),
    ),
]

C["quran-translation-tafseer-classes"] = [
    dict(
        eyebrow="Where to Begin",
        h2="Best Surahs to Start Tafseer With, and Why",
        intro="You do not have to start at the beginning of the mushaf. Most students start with the passages they recite or hear most, so the meaning reaches their salah straight away.",
        table=(["Passage", "Where", "Why start here"], [
            ["Al-Fatiha", "1:1–7", "Recited in every rakat of every prayer"],
            ["Ayat al-Kursi", "2:255", "Described by the Prophet, peace be upon him, as the greatest ayah (Sahih Muslim)"],
            ["Last two ayahs of Al-Baqarah", "2:285–286", "Recited at night, with a beautiful dua at the end"],
            ["Al-Asr", "103", "Three ayahs that sum up what saves a person from loss"],
            ["Al-Ikhlas, Al-Falaq, An-Nas", "112–114", "Belief in one Allah and seeking His protection, recited every day"],
            ["The rest of Juz Amma", "78–111", "The surahs most people recite in salah"],
            ["Luqman's advice to his son", "31:12–19", "Practical advice on belief, parents, prayer, patience and manners"],
            ["Al-Hujurat", "49", "Manners with people: checking news, no mocking, no backbiting"],
            ["Al-Kahf", "18", "Read on Fridays, with four stories about trials of faith, wealth, knowledge and power"],
            ["Yusuf", "12", "A complete story about patience and trust in Allah"],
            ["Al-Mulk", "67", "Many recite it before sleep, so knowing its meaning makes the habit richer"],
        ]),
    ),
    dict(
        eyebrow="Trusted Works",
        h2="Well-Known Tafseer Books Behind Our Lessons",
        intro="Teachers explain verses in simple words, drawing on long-trusted classical and modern works such as these. You do not need to read them yourself to follow the class.",
        cards=[
            ("Tafsir at-Tabari", "By Imam Ibn Jarir at-Tabari (died 310 AH). One of the earliest large tafseers, gathering what the Companions and their students said about each verse."),
            ("Tafsir al-Qurtubi", "By Imam al-Qurtubi (died 671 AH). Known for explaining the rulings that come from each verse."),
            ("Tafsir Ibn Kathir", "By Imam Ibn Kathir (died 774 AH). Explains the Quran by the Quran and by authentic hadith. Abridged English editions are widely available."),
            ("Tafsir al-Jalalayn", "By Jalal ad-Din al-Mahalli and Jalal ad-Din as-Suyuti. A short, line-by-line explanation, useful for a quick overview."),
            ("Tafsir as-Sa'di", "By Shaykh Abdur-Rahman as-Sa'di. Clear and simple, focused on the lessons and guidance of each passage."),
            ("Ma'ariful Qur'an", "By Mufti Muhammad Shafi. A detailed Urdu tafseer, also translated into English, popular with families from South Asia."),
        ],
        grid="",
    ),
]

C["online-islamic-studies"] = [
    dict(
        eyebrow="Syllabus by Age",
        h2="Islamic Studies Topics by Age: What Your Child Learns",
        intro="The same four areas are covered at every age, in more depth as the student grows. The teacher adjusts the pace and follows what your family practises where schools of thought differ.",
        table=(["Age", "Belief", "Worship", "Character", "Seerah and stories"], [
            ["5–7", "Allah made everything; the Kalimah; love for the Prophet, peace be upon him", "Wudu steps and the names of the five prayers", "Saying salam, thank you and JazakAllah, sharing", "Prophets Adam, Nuh and Yunus, peace be upon them"],
            ["8–11", "The six pillars of iman and the five pillars of Islam", "The full salah, basics of fasting", "Honesty, kindness to parents, controlling anger", "The life of the Prophet from his birth to the Hijrah"],
            ["12–15", "Names of Allah, angels, belief in Qadr", "Conditions of salah, Ramadan rules, basics of zakat", "Modesty, friendships and good manners online", "The Madinah years and the four rightly guided Caliphs"],
            ["Adult women", "Belief in more detail, with evidence", "Purity, salah, fasting, zakat and Hajj for women", "Rights in marriage and family, character", "The lives of the Mothers of the Believers and the women Companions"],
        ]),
    ),
    dict(
        eyebrow="Seerah Timeline",
        h2="Key Dates in the Life of the Prophet, Peace Be Upon Him",
        intro="Children learn the Seerah as a story in order. This simple timeline is the backbone of those lessons. Some dates are approximate, as historians differ by a year.",
        table=(["Year (CE)", "Event"], [
            ["About 570", "Birth in Makkah, in the Year of the Elephant"],
            ["610", "The first revelation in the Cave of Hira, at the age of 40"],
            ["About 613", "The call to Islam becomes public"],
            ["About 615", "Some Muslims migrate to Abyssinia"],
            ["619", "The Year of Sorrow: Khadijah and Abu Talib pass away"],
            ["About 621", "Al-Isra wal-Mi'raj, the Night Journey"],
            ["622", "The Hijrah to Madinah, the start of the Islamic calendar"],
            ["624", "The Battle of Badr"],
            ["625", "The Battle of Uhud"],
            ["627", "The Battle of the Trench"],
            ["628", "The Treaty of Hudaybiyyah"],
            ["630", "The Conquest of Makkah"],
            ["632", "The Farewell Hajj, and the Prophet's passing in Madinah at the age of 63"],
        ]),
    ),
]

C["online-salah-classes"] = [
    dict(
        eyebrow="Word by Word",
        h2="What to Recite in Each Position of Salah",
        intro="This is the order taught in our salah classes, with the words and their meaning. Where the schools of thought differ on a detail, the teacher follows what your family practises.",
        table=(["Position", "What to say", "Meaning", "Learn more"], [
            ["Starting", "Allahu Akbar", "Allah is the Greatest", ""],
            ["Opening dua", "Subhanakallahumma wa bihamdika, wa tabarakasmuka, wa ta'ala jadduka, wa la ilaha ghayruk", "Glory and praise be to You, O Allah. Blessed is Your name, exalted is Your majesty, and there is no god but You", "Other authentic opening duas are also used"],
            ["Before Al-Fatiha", "A'udhu billahi minash-shaytanir-rajim, Bismillahir-Rahmanir-Rahim", "I seek refuge in Allah from the rejected Shaytan. In the name of Allah, the Most Merciful", ""],
            ["Standing", "Al-Fatiha, then a short surah in the first two rakats", "", "<a href=\"../blogs/short-surahs-for-kids/\" class=\"in-link\">Short surahs</a>"],
            ["Ruku", "Subhana Rabbiyal-'Azim (3 times)", "Glory be to my Lord, the Most Great", ""],
            ["Rising", "Sami'Allahu liman hamidah. Rabbana wa lakal-hamd", "Allah hears the one who praises Him. Our Lord, all praise is Yours", ""],
            ["Sujood", "Subhana Rabbiyal-A'la (3 times)", "Glory be to my Lord, the Most High", ""],
            ["Between the two sujood", "Rabbighfir li", "My Lord, forgive me", ""],
            ["Sitting", "Attahiyat (tashahhud)", "Greetings to Allah and the testimony of faith", "<a href=\"../duas-azkar/attahiyat/\" class=\"in-link\">Attahiyat</a>"],
            ["Last sitting", "Durood-e-Ibrahim, then a dua", "Blessings on the Prophet and his family", "<a href=\"../duas-azkar/durood-e-ibrahim/\" class=\"in-link\">Durood-e-Ibrahim</a>, <a href=\"../duas-azkar/dua-e-masura/\" class=\"in-link\">Dua-e-Masura</a>"],
            ["Ending", "Assalamu 'alaykum wa rahmatullah, to the right, then the left", "Peace be upon you and the mercy of Allah", ""],
            ["After salah", "Adhkar and Tasbih Fatima", "", "<a href=\"../duas-azkar/azkar-after-namaz/\" class=\"in-link\">Azkar after namaz</a>, <a href=\"../duas-azkar/tasbih-fatima/\" class=\"in-link\">Tasbih Fatima</a>"],
        ]),
    ),
    dict(
        eyebrow="Common Mistakes",
        h2="5 Common Salah Mistakes Our Teachers Gently Correct",
        intro="These come up again and again, in children and adults alike. Each is easy to fix once someone points it out kindly.",
        cards=[
            ("Rushing ruku and sujood", "The Prophet, peace be upon him, told a man who prayed quickly to go back and pray again, and taught him to be still in each position (Sahih al-Bukhari, Sahih Muslim). The teacher counts a calm pause with the student."),
            ("Reciting only in the heart", "Most scholars say the words of the prayer must be said with the tongue, even when quiet. Students practise moving their lips softly in silent prayers."),
            ("Rushing Al-Fatiha", "The Prophet said there is no prayer for the one who does not recite Al-Fatiha (Sahih al-Bukhari, Sahih Muslim), so it is recited slowly, ayah by ayah, with correct letters."),
            ("Looking around or up", "The eyes rest on the place of sujood. Looking up during prayer was warned against by the Prophet (Sahih al-Bukhari)."),
            ("Losing count of rakats", "Students learn to build on what they are sure of and to make the two sujood of forgetfulness (sajdat as-sahw) when needed."),
        ],
        grid="",
    ),
]

C["quran-classes-for-new-muslims"] = [
    dict(
        eyebrow="A Gentle Start",
        h2="Your First 30 Days After Shahada: A Simple Learning Plan",
        intro="Nobody learns everything at once, and nobody expects you to. This is the order many revert sisters follow in their first month. Your teacher adjusts it to your pace.",
        table=(["Week", "What you learn"], [
            ["Week 1", "The meaning of the shahada, how to make wudu, and Al-Fatiha word by word with its meaning. You can pray by following along while you learn."],
            ["Week 2", "The positions of salah and the words of ruku and sujood. The five daily prayers and their times. Your first Arabic letters."],
            ["Week 3", "Surah Al-Ikhlas, the tashahhud and how to make ghusl. Simple daily duas for eating and sleeping."],
            ["Week 4", "Durood-e-Ibrahim and praying all five prayers on your own. The meaning of the short surahs you now recite."],
        ]),
    ),
    dict(
        eyebrow="Common Worries",
        h2="Questions Many New Muslim Sisters Ask in Their First Classes",
        intro="These questions come up in almost every first month. Your teacher is happy to talk them through in private.",
        cards=[
            ("\"I cannot recite in Arabic yet\"", "While you are still learning, the Prophet, peace be upon him, taught a man who could not yet learn Quran to say SubhanAllah, Alhamdulillah, La ilaha illallah and Allahu Akbar (Sunan Abi Dawud). You pray with what you know and add more each week."),
            ("\"Do I have to change my name?\"", "No. You only need to change it if its meaning is bad. Many reverts keep their name. Some choose a new one because they want to."),
            ("\"What about my past?\"", "The Prophet told Amr ibn al-As that Islam wipes out what came before it (Sahih Muslim). You start fresh."),
            ("\"My family is not Muslim\"", "Kindness to parents stays a duty, whatever their faith (Quran 31:15). Many sisters find their family's respect grows as they see the change in them."),
            ("\"I am learning so slowly\"", "The one who reads the Quran with difficulty, struggling over it, has a double reward (Sahih al-Bukhari, Sahih Muslim). Slow and steady is still progress."),
        ],
        grid="",
    ),
]

C["40-hadith-for-kids"] = [
    dict(
        eyebrow="From the Course",
        h2="Hadith Children Learn First, with a Lesson for Each",
        intro="These hadith from Imam an-Nawawi's Forty Hadith are short, easy to remember and full of daily lessons. Children usually start here before the longer ones.",
        table=(["No.", "The hadith in short", "The lesson for children", "Source"], [
            ["1", "Actions are judged by intentions", "Do good things for Allah, not to show off", "Bukhari, Muslim"],
            ["3", "Islam is built on five pillars", "The shahada, salah, zakat, fasting in Ramadan and Hajj", "Bukhari, Muslim"],
            ["12", "Leaving what does not concern you is part of good Islam", "Do not poke into other people's business", "Tirmidhi"],
            ["13", "None of you truly believes until he loves for his brother what he loves for himself", "Share, and be happy when others have good things", "Bukhari, Muslim"],
            ["15", "Whoever believes in Allah and the Last Day should say something good or stay quiet", "Think before you speak", "Bukhari, Muslim"],
            ["16", "Do not get angry", "Stay calm, sit down, make wudu when you feel angry", "Bukhari"],
            ["18", "Fear Allah wherever you are, follow a bad deed with a good one, and treat people well", "If you make a mistake, say sorry and do something good", "Tirmidhi"],
            ["19", "Be mindful of Allah and He will protect you", "Allah is always with you, so ask Him for help", "Tirmidhi"],
            ["23", "Purity is half of faith", "Keeping clean is part of being a Muslim", "Muslim"],
            ["26", "A good word is charity, and removing harm from the road is charity", "Small kind actions are worth a lot", "Bukhari, Muslim"],
            ["27", "Righteousness is good character", "Good manners are a big part of Islam", "Muslim"],
            ["35", "Do not envy one another, and be brothers as servants of Allah", "Be happy for your friends instead of jealous", "Muslim"],
            ["36", "Allah helps a person as long as he helps his brother", "Help others and Allah will help you", "Muslim"],
            ["40", "Be in this world as if you were a stranger or a traveller", "This world is a journey, so pack good deeds", "Bukhari"],
        ]),
    ),
]

C["online-duas-course"] = [
    dict(
        eyebrow="A Day of Duas",
        h2="Daily Duas from Morning to Night: The Order Children Learn Them",
        intro="Children remember duas best when each one belongs to a moment of the day. This is the daily path our duas course follows, with a full page for each dua in our free Duas and Azkar library.",
        table=(["Moment", "What to say (short form)", "Full dua"], [
            ["Waking up", "Alhamdu lillahil-ladhi ahyana ba'da ma amatana wa ilayhin-nushur", "<a href=\"../duas-azkar/sleeping-duas/\" class=\"in-link\">Sleeping and waking duas</a>"],
            ["Entering the toilet", "Allahumma inni a'udhu bika minal-khubuthi wal-khaba'ith", "<a href=\"../duas-azkar/toilet-ki-dua/\" class=\"in-link\">Toilet dua</a>"],
            ["Wudu", "Bismillah before, and the shahada after", "<a href=\"../duas-azkar/wudu-and-masjid-duas/\" class=\"in-link\">Wudu and masjid duas</a>"],
            ["Morning", "The morning adhkar", "<a href=\"../duas-azkar/morning-evening-azkar/\" class=\"in-link\">Morning and evening azkar</a>"],
            ["Eating", "Bismillah before, Alhamdulillah after", "<a href=\"../duas-azkar/khana-khane-ki-dua/\" class=\"in-link\">Khana khane ki dua</a>"],
            ["Leaving and entering home", "Bismillah, tawakkaltu 'alallah", "<a href=\"../duas-azkar/ghar-mein-dakhil-hone-ki-dua/\" class=\"in-link\">Home duas</a>"],
            ["Before study or a test", "Rabbi zidni ilma", "<a href=\"../duas-azkar/ilm-aur-imtihan-ki-dua/\" class=\"in-link\">Dua for knowledge and exams</a>"],
            ["Hearing the azan", "Repeat after the muadhin, then the dua after azan", "<a href=\"../duas-azkar/azan-ke-baad-ki-dua/\" class=\"in-link\">Azan ke baad ki dua</a>"],
            ["After salah", "Astaghfirullah (3 times), then the adhkar", "<a href=\"../duas-azkar/azkar-after-namaz/\" class=\"in-link\">Azkar after namaz</a>"],
            ["Sneezing", "Alhamdulillah, and the reply Yarhamukallah", "<a href=\"../duas-azkar/chheenk-ki-dua/\" class=\"in-link\">Sneezing dua</a>"],
            ["When someone helps you", "Jazakallahu khayran", "<a href=\"../duas-azkar/jazakallah-khair/\" class=\"in-link\">Jazakallah khair</a>"],
            ["When it rains", "Allahumma sayyiban nafi'a", "<a href=\"../duas-azkar/barish-ki-dua/\" class=\"in-link\">Rain dua</a>"],
            ["Evening", "The evening adhkar", "<a href=\"../duas-azkar/morning-evening-azkar/\" class=\"in-link\">Morning and evening azkar</a>"],
            ["Before sleep", "Bismika Allahumma amutu wa ahya, and Tasbih Fatima", "<a href=\"../duas-azkar/tasbih-fatima/\" class=\"in-link\">Tasbih Fatima</a>"],
            ["After a bad dream", "Seek refuge in Allah and tell no one", "<a href=\"../duas-azkar/bure-khwab-ki-dua/\" class=\"in-link\">Bad dream dua</a>"],
        ]),
    ),
]

_THEMES = {
    78: "The great news of the Day of Judgement, and Allah's signs in creation",
    79: "The angels who take the souls, Musa and Pharaoh, and the Hour",
    80: "The blind man who came to learn, and the worth of every sincere seeker",
    81: "The sun folded up and the events of the Last Day",
    82: "The sky torn apart, and the angels who record every deed",
    83: "A warning to those who cheat in weights and measures",
    84: "The sky split open, and receiving one's record",
    85: "The believers of the ditch who held firm to their faith",
    86: "The night star, and the guardian over every soul",
    87: "Glorify your Lord, the Most High; the Hereafter is better and lasting",
    88: "The overwhelming event, and the signs in camels, sky and mountains",
    89: "The dawn, the nations of Ad and Thamud and Pharaoh, and the soul at peace",
    90: "The city, and the steep path of freeing slaves and feeding the hungry",
    91: "The sun; success for the one who purifies the soul",
    92: "The night; the generous and the miserly and their two paths",
    93: "The morning light; Allah has not abandoned His Prophet; care for orphans",
    94: "The opened chest; with hardship comes ease",
    95: "The fig and the olive; people created in the best form",
    96: "The first revelation: Read in the name of your Lord",
    97: "The Night of Decree, better than a thousand months",
    98: "The clear proof; worship Allah sincerely",
    99: "The earthquake; even an atom's weight of good will be seen",
    100: "The charging horses; people are ungrateful to their Lord",
    101: "The striking calamity, and the heavy and light scales",
    102: "Competing for more distracts you until the grave",
    103: "Time, and the four qualities that save from loss",
    104: "A warning to the slanderer who hoards wealth",
    105: "The army of the elephant destroyed by birds",
    106: "Allah's favour on Quraysh, so worship the Lord of this House",
    107: "Neglecting orphans, careless prayer and refusing small kindness",
    108: "Al-Kawthar, a gift to the Prophet; pray and sacrifice",
    109: "To you your religion, and to me mine",
    110: "Allah's help and victory; glorify Him and seek forgiveness",
    111: "Abu Lahab and his wife",
    112: "Allah is One, the Eternal Refuge",
    113: "Seeking refuge from the evil of creation, darkness, magic and envy",
    114: "Seeking refuge from the whisperer",
}


def _juz_rows():
    rows = []
    for n in range(114, 77, -1):
        s = _QD[n - 1]
        rows.append([str(n), AR(fix(s["name"])) + f'<br><b>{s["transliteration"]}</b>', str(s["total_verses"]), _THEMES[n]])
    return rows


C["juz-amma-memorization-online"] = [
    dict(
        eyebrow="All 37 Surahs",
        h2="Juz Amma Surah List: Ayahs and Meaning in One Line",
        intro="Every surah of Juz Amma, in the order most children memorise them, from An-Nas back to An-Naba. Ayah counts follow the standard Hafs count used in most mushafs.",
        table=(["No.", "Surah", "Ayahs", "What it is about"], _juz_rows()),
    ),
]
