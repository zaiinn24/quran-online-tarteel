# -*- coding: utf-8 -*-
"""New dua pages (part A: prayer and daily life). Arabic: ("H", n[, w0, w1]) = Hisn al-Muslim item n from data/hisn-ar.json
(hisnmuslim.com text, tatweel removed), ("Q", surah, ayah, w0, w1) = King Fahd Complex Uthmani text.
Transliteration, English and Roman Urdu meanings written by Quran Online Tarteel. References: collection + Hisn al-Muslim number."""

D = "2026-12-07"
L = lambda h, t: f'<a href="../../{h}" class="in-link">{t}</a>'
LD = lambda h, t: f'<a href="../{h}/" class="in-link">{t}</a>'

PAGES_A = {}

PAGES_A["namaz-ki-duain"] = dict(
    date=D, cat="daily", short="الصَّلَاة",
    title="Namaz ki Duain: Sana, Ruku, Sajda and Jalsa Duas with Meaning",
    desc="All the short duas said inside namaz: Sana, ruku and sajda tasbih, qawmah and the dua between the two sajdas, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Namaz ki Duain <span class="gold">(Duas Inside Salah)</span>', ar_title="أَذْكَار الصَّلَاة",
    eyebrow="Step by Step Through the Prayer", card="Sana, ruku, sajda and the words between the two sajdas.",
    intro=("Every position in namaz has its own words of remembrance. This page follows the prayer from the opening takbir to the last sajda: "
           "the Sana after Allahu Akbar, the tasbih of ruku, what to say when standing up again, the tasbih of sajda and the short dua in the sitting between the two sajdas. "
           f"The Tashahhud, Durood and the dua before salam have their own pages: {LD('attahiyat', 'Attahiyat')}, {LD('durood-e-ibrahim', 'Durood-e-Ibrahim')} and {LD('dua-e-masura', 'Dua-e-Masura')}. "
           "Children usually learn the Sana and the two tasbihs first, because they are short and repeated in every rakah."),
    items=[
        ("Sana (opening dua after the first takbir)", ("H", 28), "Subḥānaka Allāhumma wa biḥamdika, wa tabāraka-smuka, wa ta`ālā jadduka, wa lā ilāha ghayruka.",
         "Glory be to You, O Allah, and all praise is Yours. Blessed is Your name, high is Your majesty, and there is no god other than You.",
         "Ae Allah, Tu paak hai aur tamam tareef Teri hai. Tera naam barkat wala hai, Teri shaan buland hai, aur Tere siwa koi mabood nahin.", "1", "Abu Dawud; At-Tirmidhi (Hisn al-Muslim 28)"),
        ("Another opening dua", ("H", 27), "Allāhumma bā`id baynī wa bayna khaṭāyāya kamā bā`adta baynal-mashriqi wal-maghrib. Allāhumma naqqinī min khaṭāyāya kamā yunaqqath-thawbul-abyaḍu minad-danas. Allāhummaghsilnī min khaṭāyāya bith-thalji wal-mā'i wal-barad.",
         "O Allah, put a distance between me and my sins as You have put a distance between the east and the west. O Allah, cleanse me of my sins as a white cloth is cleansed of dirt. O Allah, wash my sins away with snow, water and hail.",
         "Ae Allah, mere aur mere gunahon ke darmiyan itna faasla kar de jitna Tu ne mashriq aur maghrib ke darmiyan rakha hai. Ae Allah, mujhe gunahon se aise saaf kar de jaise safed kapda mail se saaf kiya jata hai. Ae Allah, mere gunah barf, paani aur olon se dho de.", "1", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 27)"),
        ("In ruku (bowing)", ("H", 33, 0, 2), "Subḥāna Rabbiyal-`Aẓīm.", "Glory be to my Lord, the Most Great.", "Paak hai mera Rab jo azmat wala hai.", "3", "Sahih Muslim; Abu Dawud (Hisn al-Muslim 33)"),
        ("Rising from ruku", ("H", 38), "Sami`allāhu liman ḥamidah.", "Allah hears the one who praises Him.", "Allah ne us ki sun li jis ne Us ki tareef ki.", "1", "Sahih al-Bukhari (Hisn al-Muslim 38)"),
        ("Standing after ruku (qawmah)", ("H", 39), "Rabbanā wa lakal-ḥamd, ḥamdan kathīran ṭayyiban mubārakan fīh.",
         "Our Lord, and to You belongs all praise: abundant, pure and blessed praise.", "Ae hamare Rab, aur tamam tareef Teri hi hai, bahut zyada, paakeeza aur barkat wali tareef.", "1", "Sahih al-Bukhari (Hisn al-Muslim 39)"),
        ("In sajda (prostration)", ("H", 41, 0, 2), "Subḥāna Rabbiyal-A`lā.", "Glory be to my Lord, the Most High.", "Paak hai mera Rab jo sab se buland hai.", "3", "Sahih Muslim; Abu Dawud (Hisn al-Muslim 41)"),
        ("In ruku and sajda (asking forgiveness)", ("H", 34), "Subḥānaka Allāhumma Rabbanā wa biḥamdika, Allāhummaghfir lī.",
         "Glory be to You, O Allah our Lord, and all praise is Yours. O Allah, forgive me.", "Ae Allah hamare Rab, Tu paak hai aur tamam tareef Teri hai. Ae Allah, mujhe maaf farma.", "1", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 34)"),
        ("Between the two sajdas (jalsa)", ("H", 48), "Rabbighfir lī, Rabbighfir lī.", "My Lord, forgive me. My Lord, forgive me.", "Mere Rab, mujhe maaf farma. Mere Rab, mujhe maaf farma.", "", "Abu Dawud; Ibn Majah (Hisn al-Muslim 48)"),
        ("Between the two sajdas (longer dua)", ("H", 49), "Allāhummaghfir lī, warḥamnī, wahdinī, wajburnī, wa `āfinī, warzuqnī, warfa`nī.",
         "O Allah, forgive me, have mercy on me, guide me, mend what is broken in me, keep me well, provide for me and raise me in rank.",
         "Ae Allah, mujhe maaf farma, mujh par reham farma, mujhe hidayat de, meri kami poori kar, mujhe aafiyat de, mujhe rizq de aur mera darja buland kar.", "1", "Abu Dawud; At-Tirmidhi; Ibn Majah (Hisn al-Muslim 49)"),
    ],
    faqs=[("Which namaz duas should a beginner learn first?", "Start with the Sana, Subhana Rabbiyal Azim for ruku and Subhana Rabbiyal A'la for sajda. They are short and repeated in every rakah. After that learn Attahiyat, Durood-e-Ibrahim and Dua-e-Masura."),
          ("How many times do you say the ruku and sajda tasbih?", "At least three times each is the common practice. You may say more, but always an odd number is a good habit, as many scholars recommend."),
          ("Can children learn these duas online?", f"Yes. Our female teachers teach every namaz dua with correct pronunciation in our {L('online-islamic-studies/', 'Islamic studies classes')} for kids and women, and the first 2 classes are free.")],
)

PAGES_A["attahiyat"] = dict(
    date=D, cat="daily kids", short="التَّشَهُّد",
    title="Attahiyat (Tashahhud) in Arabic, English and Urdu with Meaning",
    desc="Attahiyat lillahi wa salawatu wa tayyibat: the full Tashahhud said in every sitting of namaz, with Arabic, easy transliteration, word meaning in English and Roman Urdu, and when to read it.",
    h1='Attahiyat <span class="gold">(Tashahhud) with Meaning</span>', ar_title="التَّحِيَّات",
    eyebrow="The Sitting in Every Namaz", card="The Tashahhud of every sitting, with meaning.",
    intro=("Attahiyat, also called the Tashahhud, is read in every sitting of namaz: once in the middle of a three or four rakah prayer and again in the last sitting before Durood and salam. "
           "The Prophet, peace be upon him, taught these words to his companions the way he taught them a surah of the Quran. "
           "They greet Allah, send peace on the Prophet and on every righteous servant, and end with the shahadah. "
           f"In the final sitting, read {LD('durood-e-ibrahim', 'Durood-e-Ibrahim')} after Attahiyat and then a {LD('dua-e-masura', 'dua before salam')}."),
    items=[
        ("Attahiyat (the Tashahhud)", ("H", 52), "At-taḥiyyātu lillāhi waṣ-ṣalawātu waṭ-ṭayyibāt. As-salāmu `alayka ayyuhan-nabiyyu wa raḥmatullāhi wa barakātuh. As-salāmu `alaynā wa `alā `ibādillāhiṣ-ṣāliḥīn. Ash-hadu an lā ilāha illallāh, wa ash-hadu anna Muḥammadan `abduhū wa rasūluh.",
         "All greetings, prayers and good words are for Allah. Peace be upon you, O Prophet, and the mercy of Allah and His blessings. Peace be upon us and upon the righteous servants of Allah. I bear witness that there is no god but Allah, and I bear witness that Muhammad is His servant and Messenger.",
         "Tamam qauli, badani aur maali ibadatein Allah ke liye hain. Ae Nabi, aap par salam ho, Allah ki rehmat aur Us ki barkatein hon. Hum par aur Allah ke tamam nek bandon par salam ho. Main gawahi deta hoon ke Allah ke siwa koi mabood nahin, aur main gawahi deta hoon ke Muhammad (ﷺ) Us ke bande aur Rasool hain.",
         "1", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 52)"),
    ],
    faqs=[("When is Attahiyat read in namaz?", "In every sitting. In a two rakah prayer you read it once before salam. In three and four rakah prayers you read it in the middle sitting after the second rakah and again in the last sitting."),
          ("What do you read after Attahiyat?", "In the middle sitting you stand up after Attahiyat. In the last sitting you read Durood-e-Ibrahim, then a dua such as Dua-e-Masura, and then say salam."),
          ("How can my child memorise Attahiyat?", f"Break it into four short parts, learn one part a day and repeat the earlier parts each time. A teacher who listens daily makes it much faster; see our {L('online-islamic-studies/', 'Islamic studies classes')}.")],
)

PAGES_A["durood-e-ibrahim"] = dict(
    date=D, cat="daily kids", short="الصَّلَاة<br>عَلَى النَّبِيّ",
    title="Durood-e-Ibrahim (Durood Sharif) in Arabic with English & Urdu Meaning",
    desc="Durood-e-Ibrahim, the Durood read in the last sitting of every namaz: Allahumma salli ala Muhammad, with Arabic, transliteration, meaning in English and Roman Urdu, and a second authentic wording.",
    h1='Durood-e-Ibrahim <span class="gold">(Durood Sharif)</span>', ar_title="اللَّهُمَّ صَلِّ",
    eyebrow="Sending Blessings on the Prophet ﷺ", card="The Durood of namaz in two authentic wordings.",
    intro=("Durood-e-Ibrahim is the Durood the Prophet, peace be upon him, taught when his companions asked how to send blessings on him. "
           "It is read in the last sitting of every namaz, after Attahiyat, and it is also the best Durood to read at any time of the day. "
           "It asks Allah to send blessings and barakah on the Prophet and his family as He did on Prophet Ibrahim and his family. "
           f"Below are the well-known wording and a second authentic wording. After it, finish the prayer with a {LD('dua-e-masura', 'dua before salam')}."),
    items=[
        ("Durood-e-Ibrahim", ("H", 53), "Allāhumma ṣalli `alā Muḥammadin wa `alā āli Muḥammad, kamā ṣallayta `alā Ibrāhīma wa `alā āli Ibrāhīm, innaka Ḥamīdun Majīd. Allāhumma bārik `alā Muḥammadin wa `alā āli Muḥammad, kamā bārakta `alā Ibrāhīma wa `alā āli Ibrāhīm, innaka Ḥamīdun Majīd.",
         "O Allah, send Your blessings on Muhammad and the family of Muhammad, as You sent blessings on Ibrahim and the family of Ibrahim; You are Praiseworthy, Glorious. O Allah, send barakah on Muhammad and the family of Muhammad, as You sent barakah on Ibrahim and the family of Ibrahim; You are Praiseworthy, Glorious.",
         "Ae Allah, Muhammad (ﷺ) aur aal-e-Muhammad par rehmat naazil farma jaise Tu ne Ibrahim aur aal-e-Ibrahim par rehmat naazil farmai, beshak Tu tareef wala, buzurgi wala hai. Ae Allah, Muhammad (ﷺ) aur aal-e-Muhammad par barkat naazil farma jaise Tu ne Ibrahim aur aal-e-Ibrahim par barkat naazil farmai, beshak Tu tareef wala, buzurgi wala hai.",
         "1", "Sahih al-Bukhari (Hisn al-Muslim 53)"),
        ("Another authentic wording", ("H", 54), "Allāhumma ṣalli `alā Muḥammadin wa `alā azwājihī wa dhurriyyatih, kamā ṣallayta `alā āli Ibrāhīm. Wa bārik `alā Muḥammadin wa `alā azwājihī wa dhurriyyatih, kamā bārakta `alā āli Ibrāhīm, innaka Ḥamīdun Majīd.",
         "O Allah, send blessings on Muhammad, his wives and his descendants, as You sent blessings on the family of Ibrahim; and send barakah on Muhammad, his wives and his descendants, as You sent barakah on the family of Ibrahim. You are Praiseworthy, Glorious.",
         "Ae Allah, Muhammad (ﷺ), aap ki biwiyon aur aap ki aulad par rehmat naazil farma jaise Tu ne aal-e-Ibrahim par rehmat naazil farmai; aur Muhammad (ﷺ), aap ki biwiyon aur aulad par barkat naazil farma jaise Tu ne aal-e-Ibrahim par barkat naazil farmai. Beshak Tu tareef wala, buzurgi wala hai.",
         "1", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 54)"),
    ],
    faqs=[("Is Durood-e-Ibrahim the same as Durood Sharif?", "Durood Sharif is any sending of blessings on the Prophet, peace be upon him. Durood-e-Ibrahim is the wording he taught himself, so it is the most complete Durood and the one read in namaz."),
          ("When should Durood-e-Ibrahim be read?", "In the last sitting of every namaz after Attahiyat. It is also good to read it often during the day, especially on Friday and whenever the Prophet's name is mentioned."),
          ("Can kids learn Durood-e-Ibrahim easily?", f"Yes. Its two halves are almost the same, which makes it easy to memorise. Our {L('online-islamic-studies/', 'Islamic studies classes')} teach it with meaning and correct pronunciation.")],
)

PAGES_A["dua-e-masura"] = dict(
    date=D, cat="daily", short="قَبْلَ<br>السَّلَام",
    title="Dua-e-Masura: Allahumma Inni Zalamtu Nafsi with Meaning",
    desc="Dua-e-Masura, the dua read after Durood in the last sitting of namaz: Allahumma inni zalamtu nafsi zulman kathira, with Arabic, transliteration, meaning in English and Roman Urdu, plus other authentic duas before salam.",
    h1='Dua-e-Masura <span class="gold">(Dua Before Salam)</span>', ar_title="ظَلَمْتُ نَفْسِي",
    eyebrow="The Last Dua in Namaz", card="Allahumma inni zalamtu nafsi, and other duas before salam.",
    intro=("Dua-e-Masura is the name given in Pakistan and across South Asia to the dua read after Durood-e-Ibrahim in the final sitting of namaz, just before salam. "
           "The best known is the dua the Prophet, peace be upon him, taught Abu Bakr: Allahumma inni zalamtu nafsi. "
           "The Sunnah also teaches other short duas for this moment, so you can read one of them or more. "
           f"The full order of the last sitting is {LD('attahiyat', 'Attahiyat')}, then {LD('durood-e-ibrahim', 'Durood-e-Ibrahim')}, then one of these duas, then salam."),
    items=[
        ("Dua-e-Masura (taught to Abu Bakr)", ("H", 57), "Allāhumma innī ẓalamtu nafsī ẓulman kathīran, wa lā yaghfirudh-dhunūba illā Ant, faghfir lī maghfiratan min `indika warḥamnī, innaka Antal-Ghafūrur-Raḥīm.",
         "O Allah, I have wronged myself greatly, and no one forgives sins except You. So forgive me with forgiveness from You and have mercy on me. You are the Forgiving, the Merciful.",
         "Ae Allah, main ne apni jaan par bahut zulm kiya, aur Tere siwa koi gunah maaf nahin karta. Pas mujhe Apni taraf se khaas maghfirat ata farma aur mujh par reham farma, beshak Tu hi bakhshne wala, reham karne wala hai.",
         "1", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 57)"),
        ("Protection from four things", ("H", 55), "Allāhumma innī a`ūdhu bika min `adhābil-qabr, wa min `adhābi jahannam, wa min fitnatil-maḥyā wal-mamāt, wa min sharri fitnatil-masīḥid-dajjāl.",
         "O Allah, I seek Your protection from the punishment of the grave, from the punishment of Hell, from the trials of life and death, and from the evil of the trial of the False Messiah.",
         "Ae Allah, main Teri panah mangta hoon qabr ke azaab se, jahannam ke azaab se, zindagi aur maut ke fitnon se, aur Maseeh Dajjal ke fitne ki buraai se.", "1", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 55)"),
        ("For help in worship", ("H", 59), "Allāhumma a`innī `alā dhikrika wa shukrika wa ḥusni `ibādatik.",
         "O Allah, help me to remember You, to thank You and to worship You well.", "Ae Allah, Apne zikr, Apne shukr aur Apni behtareen ibadat par meri madad farma.", "1", "Abu Dawud; An-Nasa'i (Hisn al-Muslim 59)"),
        ("Asking for Jannah", ("H", 61), "Allāhumma innī as'alukal-jannata wa a`ūdhu bika minan-nār.",
         "O Allah, I ask You for Paradise and I seek Your protection from the Fire.", "Ae Allah, main Tujh se jannat mangta hoon aur jahannam se Teri panah mangta hoon.", "1", "Abu Dawud (Hisn al-Muslim 61)"),
    ],
    faqs=[("Is Dua-e-Masura compulsory in namaz?", "No. It is a Sunnah dua. Your namaz is valid without it, but it is a great reward to ask Allah before salam, as the Prophet, peace be upon him, taught."),
          ("Which Dua-e-Masura is most common?", "Allahumma inni zalamtu nafsi zulman kathira is the one most people in Pakistan and across South Asia learn as Dua-e-Masura. Rabbana atina fid-dunya hasanah is also widely read at this point."),
          ("Can I read more than one dua before salam?", "Yes. You may read one or several of these duas, and you may also ask Allah for your own needs in your own words before salam in non-fard prayers.")],
)

PAGES_A["dua-e-qunoot"] = dict(
    date=D, cat="daily", short="القُنُوت",
    title="Dua-e-Qunoot (Witr Dua) in Arabic with English & Urdu Meaning",
    desc="Dua-e-Qunoot for Witr namaz: Allahummahdini fiman hadait and Allahumma inna nasta'inuka, with Arabic, transliteration, meaning in English and Roman Urdu, and what to say after Witr.",
    h1='Dua-e-Qunoot <span class="gold">(Witr Dua)</span>', ar_title="دُعَاء القُنُوت",
    eyebrow="For the Witr Prayer", card="The Qunoot of Witr and the dhikr after it.",
    intro=("Dua-e-Qunoot is read in the Witr prayer, the odd-numbered prayer that ends the night. "
           "The Prophet, peace be upon him, taught his grandson al-Hasan the first dua below, Allahummahdini fiman hadait. "
           "Many Hanafi families in Pakistan and across South Asia read a longer dua that begins Allahumma inna nasta'inuka; the version reported in Hisn al-Muslim from Umar, may Allah be pleased with him, is given below. "
           "Both are authentic ways of making Qunoot, so read the one your family and your teacher follow. After Witr, say the short dhikr at the end of this page."),
    items=[
        ("Qunoot taught to al-Hasan", ("H", 116), "Allāhummahdinī fīman hadayt, wa `āfinī fīman `āfayt, wa tawallanī fīman tawallayt, wa bārik lī fīmā a`ṭayt, wa qinī sharra mā qaḍayt, fa innaka taqḍī wa lā yuqḍā `alayk, innahū lā yadhillu man wālayt, (wa lā ya`izzu man `ādayt), tabārakta Rabbanā wa ta`ālayt.",
         "O Allah, guide me among those You have guided, keep me well among those You have kept well, take care of me among those You take care of, bless me in what You have given, and protect me from the evil of what You have decreed. You decree and no one decrees over You. The one You befriend is never humbled, (and the one You oppose is never honoured). Blessed are You, our Lord, and Exalted.",
         "Ae Allah, mujhe un logon mein hidayat de jinhein Tu ne hidayat di, mujhe un mein aafiyat de jinhein Tu ne aafiyat di, mera kaam Apne zimme le jaise Tu ne un ka liya, jo Tu ne mujhe diya us mein barkat de, aur Apne faisle ki buraai se mujhe bacha. Tu hi faisla karta hai aur Tere khilaf koi faisla nahin hota. Jise Tu dost bana le woh zaleel nahin hota (aur jise Tu dushman samjhe woh izzat nahin pata). Ae hamare Rab, Tu barkat wala aur buland hai.",
         "1", "Abu Dawud; At-Tirmidhi; An-Nasa'i; Ibn Majah (Hisn al-Muslim 116)"),
        ("Qunoot reported from Umar (Allahumma iyyaka na'budu)", ("H", 118), "Allāhumma iyyāka na`bud, wa laka nuṣallī wa nasjud, wa ilayka nas`ā wa naḥfid, narjū raḥmataka wa nakhshā `adhābak, inna `adhābaka bil-kāfirīna mulḥaq. Allāhumma innā nasta`īnuka wa nastaghfiruk, wa nuthnī `alaykal-khayra wa lā nakfuruk, wa nu'minu bika wa nakhḍa`u lak, wa nakhla`u man yakfuruk.",
         "O Allah, You alone we worship, to You we pray and prostrate, towards You we hurry and strive. We hope for Your mercy and fear Your punishment; Your punishment will reach the disbelievers. O Allah, we ask You for help and forgiveness, we praise You with all good and are not ungrateful to You, we believe in You and submit to You, and we leave whoever disbelieves in You.",
         "Ae Allah, hum Teri hi ibadat karte hain, Tere hi liye namaz parhte aur sajda karte hain, Teri hi taraf daudte aur koshish karte hain. Hum Teri rehmat ki umeed rakhte hain aur Tere azaab se darte hain; beshak Tera azaab kafiron ko pohanchne wala hai. Ae Allah, hum Tujh se madad aur maghfirat mangte hain, Teri achhi tareef karte hain aur Teri nashukri nahin karte, Tujh par imaan laate hain aur Tere aage jhukte hain, aur jo Tera inkar kare us se alag hote hain.",
         "1", "Al-Bayhaqi, from Umar (Hisn al-Muslim 118)"),
        ("Protection in Your pleasure", ("H", 117), "Allāhumma innī a`ūdhu biriḍāka min sakhaṭik, wa bimu`āfātika min `uqūbatik, wa a`ūdhu bika mink, lā uḥṣī thanā'an `alayk, Anta kamā athnayta `alā nafsik.",
         "O Allah, I seek refuge in Your pleasure from Your anger, in Your pardon from Your punishment, and in You from You. I cannot count Your praise; You are as You have praised Yourself.",
         "Ae Allah, main Teri raza ki panah mangta hoon Teri narazgi se, Teri maafi ki panah Tere azaab se, aur Teri hi panah mangta hoon Tujh se. Main Teri tareef ginn nahin sakta; Tu waisa hi hai jaisi Tu ne khud apni tareef farmai.",
         "1", "Abu Dawud; At-Tirmidhi; An-Nasa'i; Ibn Majah (Hisn al-Muslim 117)"),
        ("After finishing Witr", ("H", 119, 0, 2), "Subḥānal-Malikil-Quddūs. (On the third time, raise your voice and add: Rabbil-malā'ikati war-rūḥ.)",
         "Glory be to the King, the Most Holy. On the third time: Lord of the angels and of Jibreel.",
         "Paak hai Badshah, nihayat muqaddas. Teesri martaba buland awaaz se kahein: farishton aur Jibreel ka Rab.", "3", "An-Nasa'i; Ad-Daraqutni (Hisn al-Muslim 119)"),
    ],
    faqs=[("When is Dua-e-Qunoot read in Witr?", "In the last rakah of Witr. Many Hanafi families read it before ruku after raising the hands with takbir; others read it after rising from ruku. Follow the way your teacher or local mosque follows."),
          ("What if I do not know Dua-e-Qunoot yet?", "Until you learn it, you may read any short dua from the Quran, such as Rabbana atina fid-dunya hasanah, and keep practising Dua-e-Qunoot until it is memorised."),
          ("Can my child learn Dua-e-Qunoot online?", f"Yes. It is one of the longer duas, so a teacher helps a lot. Our {L('online-islamic-studies/', 'Islamic studies classes')} teach it line by line with meaning.")],
)

PAGES_A["istikhara-dua"] = dict(
    date=D, cat="daily", short="الاسْتِخَارَة",
    title="Istikhara Dua and How to Pray Salat al-Istikhara (with Meaning)",
    desc="The Istikhara dua the Prophet taught for every decision, with Arabic, transliteration, meaning in English and Roman Urdu, and simple steps for praying Istikhara for marriage, a job or travel.",
    h1='Istikhara Dua <span class="gold">and How to Pray It</span>', ar_title="الاسْتِخَارَة",
    eyebrow="Asking Allah for the Best Choice", card="The dua for decisions, with simple steps.",
    intro=("Istikhara means asking Allah to choose what is best for you. Jabir, may Allah be pleased with him, said the Prophet, peace be upon him, taught them Istikhara in all matters, just as he taught them a surah of the Quran. "
           "When you are deciding about marriage, a job, a move, study or travel, pray two rakah of nafl prayer and then read this dua, naming your matter where it says hadhal-amr. "
           "Istikhara is not about dreams or signs; it is asking Allah to make the good choice easy and to turn you away from the harmful one. "
           "After it, also take advice from people you trust, then go ahead with what feels right."),
    items=[
        ("The Istikhara dua", [("H", 74, 37, 63), ("H", 74, 68, 74), ("H", 74, 81, 101), ("H", 74, 108, 119)], "Allāhumma innī astakhīruka bi`ilmik, wa astaqdiruka biqudratik, wa as'aluka min faḍlikal-`aẓīm, fa innaka taqdiru wa lā aqdir, wa ta`lamu wa lā a`lam, wa Anta `allāmul-ghuyūb. Allāhumma in kunta ta`lamu anna hādhal-amra (name your matter) khayrun lī fī dīnī wa ma`āshī wa `āqibati amrī, faqdurhu lī wa yassirhu lī thumma bārik lī fīh. Wa in kunta ta`lamu anna hādhal-amra sharrun lī fī dīnī wa ma`āshī wa `āqibati amrī, faṣrifhu `annī waṣrifnī `anhu, waqdur liyal-khayra ḥaythu kān, thumma arḍinī bih.",
         "O Allah, I ask You to choose for me with Your knowledge, I ask You to give me ability with Your power, and I ask You from Your great bounty. You are able and I am not; You know and I do not; You are the Knower of the unseen. O Allah, if You know that this matter (name it) is good for me in my religion, my life and my end, then decree it for me, make it easy for me and bless me in it. And if You know that this matter is bad for me in my religion, my life and my end, then turn it away from me and turn me away from it, decree for me what is good wherever it is, and make me content with it.",
         "Ae Allah, main Tere ilm ke zariye Tujh se bhalai talab karta hoon, Teri qudrat ke zariye Tujh se taaqat mangta hoon, aur Tere azeem fazl ka sawal karta hoon. Tu qudrat rakhta hai aur main nahin rakhta, Tu jaanta hai aur main nahin jaanta, aur Tu ghaib ki baatein khoob jaanne wala hai. Ae Allah, agar Tere ilm mein yeh kaam (apna kaam zehan mein laayein) mere deen, meri zindagi aur mere anjaam ke liye behtar hai to ise mere liye muqaddar kar de, aasaan kar de, phir is mein barkat de. Aur agar Tere ilm mein yeh kaam mere deen, zindagi aur anjaam ke liye bura hai to ise mujh se door kar de aur mujhe is se door kar de, aur jahan bhi bhalai ho mere liye muqaddar kar de, phir mujhe us par raazi kar de.",
         "1", "Sahih al-Bukhari (Hisn al-Muslim 74)"),
    ],
    faqs=[("How do I pray Istikhara step by step?", "Make wudu, pray two rakah of nafl prayer with the intention of Istikhara, then after salam praise Allah, send Durood on the Prophet and read the Istikhara dua, thinking of your matter where it says hadhal-amr. Then go ahead with your decision and trust Allah."),
          ("Do I have to see a dream after Istikhara?", "No. Nothing in the hadith says you must see a dream or a sign. Istikhara asks Allah to make the good choice easy and to turn you from the bad one; you can repeat it if you are still unsure."),
          ("Can I pray Istikhara for marriage or a job?", "Yes. The Prophet, peace be upon him, taught it for all matters, big and small, including marriage, work, study, travel and buying a home.")],
)

PAGES_A["azan-ke-baad-ki-dua"] = dict(
    date=D, cat="daily", short="الأَذَان",
    title="Azan ke Baad ki Dua (Dua After Adhan) with Meaning in English & Urdu",
    desc="What to say when you hear the azan and the dua after azan: Allahumma Rabba hadhihid-da'watit-tammah, with Arabic, transliteration, meaning in English and Roman Urdu, and its reward.",
    h1='Azan ke Baad ki Dua <span class="gold">(Dua After Adhan)</span>', ar_title="الدَّعْوَة التَّامَّة",
    eyebrow="Answering the Call to Prayer", card="Replying to the azan and the dua after it.",
    intro=("When you hear the azan, the Sunnah is to repeat the words of the muezzin quietly, except at Hayya alas-salah and Hayya alal-falah, where you say La hawla wa la quwwata illa billah. "
           "After the shahadah you can add the words below, then send Durood on the Prophet, peace be upon him, and read the dua after azan. "
           "The Prophet promised his intercession on the Day of Judgement to the one who reads this dua. "
           "The time between the azan and the iqamah is also a time when duas are not turned back, so it is a good moment for your own requests."),
    items=[
        ("At Hayya alas-salah and Hayya alal-falah", ("H", 22, 14, 19), "Lā ḥawla wa lā quwwata illā billāh.",
         "There is no power and no strength except with Allah.", "Allah ki taufeeq ke baghair na koi taaqat hai na quwwat.", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 22)"),
        ("After the muezzin's shahadah", ("H", 23, 1, 22), "Wa anā ash-hadu an lā ilāha illallāhu waḥdahū lā sharīka lah, wa anna Muḥammadan `abduhū wa rasūluh. Raḍītu billāhi Rabban, wa bi Muḥammadin rasūlan, wa bil-islāmi dīnā.",
         "And I too bear witness that there is no god but Allah alone, with no partner, and that Muhammad is His servant and Messenger. I am pleased with Allah as my Lord, with Muhammad as Messenger and with Islam as my religion.",
         "Aur main bhi gawahi deta hoon ke Allah ke siwa koi mabood nahin, woh akela hai, Us ka koi shareek nahin, aur Muhammad (ﷺ) Us ke bande aur Rasool hain. Main Allah ke Rab hone, Muhammad (ﷺ) ke Rasool hone aur Islam ke deen hone par raazi hoon.", "1", "Sahih Muslim (Hisn al-Muslim 23)"),
        ("The dua after azan", ("H", 25, 1, 20), "Allāhumma Rabba hādhihid-da`watit-tāmmah, waṣ-ṣalātil-qā'imah, āti Muḥammadanil-wasīlata wal-faḍīlah, wab`ath-hu maqāman maḥmūdanil-ladhī wa`adtah, (innaka lā tukhliful-mī`ād).",
         "O Allah, Lord of this perfect call and of the prayer about to be established, give Muhammad al-Wasilah and the virtue, and raise him to the praised station You promised him. (You never break Your promise.)",
         "Ae Allah, is kaamil pukaar aur qaim hone wali namaz ke Rab, Muhammad (ﷺ) ko waseela aur fazilat ata farma, aur unhein us maqam-e-mahmood par pohancha jis ka Tu ne un se wada kiya hai. (Beshak Tu wada khilafi nahin karta.)", "1", "Sahih al-Bukhari; the last line in brackets in Al-Bayhaqi (Hisn al-Muslim 25)"),
    ],
    faqs=[("What is the reward of the dua after azan?", "The Prophet, peace be upon him, said that whoever reads this dua after hearing the call to prayer will have his intercession on the Day of Judgement (Sahih al-Bukhari)."),
          ("Should women and children reply to the azan too?", "Yes. Anyone who hears the azan can repeat it and read the dua after it, at home or anywhere else."),
          ("Is dua accepted between azan and iqamah?", "The Prophet, peace be upon him, said that dua between the adhan and the iqamah is not rejected (Abu Dawud, At-Tirmidhi), so it is a good time to ask for your needs.")],
)

PAGES_A["sajda-e-tilawat-ki-dua"] = dict(
    date=D, cat="quran", short="سُجُود<br>التِّلَاوَة",
    title="Sajda-e-Tilawat ki Dua (Dua for Sajdah of Quran Recitation)",
    desc="What to say in Sajda-e-Tilawat, the prostration when you recite or hear a verse of sajdah: Sajada wajhi lilladhi khalaqahu, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Sajda-e-Tilawat ki Dua <span class="gold">(Sajdah of Recitation)</span>', ar_title="سَجَدَ وَجْهِي",
    eyebrow="When You Reach a Verse of Sajdah", card="What to say in the prostration of recitation.",
    intro=("The Quran has verses of sajdah, marked in most copies with a sign in the margin. When you recite or hear one, the Sunnah is to make one sajda, called Sajda-e-Tilawat. "
           "In it you can say the normal tasbih of sajda, Subhana Rabbiyal A'la, and you can add the duas below that the Prophet, peace be upon him, said in this prostration. "
           "Children who are learning to read the Quran with Tajweed meet these verses often, so it helps to learn this dua early."),
    items=[
        ("In the sajda of recitation", ("H", 50), "Sajada wajhī lilladhī khalaqahū, wa shaqqa sam`ahū wa baṣarahū biḥawlihī wa quwwatih, fatabārakallāhu aḥsanul-khāliqīn.",
         "My face has prostrated to the One who created it and opened its hearing and sight by His power and strength. Blessed is Allah, the best of creators.",
         "Mera chehra us zaat ke aage sajda karta hai jis ne ise paida kiya aur apni taaqat aur quwwat se is ke kaan aur aankhein khol dein. Pas Allah barkat wala hai, sab se behtareen paida karne wala.", "1", "At-Tirmidhi; Al-Hakim (Hisn al-Muslim 50)"),
        ("Asking for reward through it", ("H", 51), "Allāhummaktub lī bihā `indaka ajrā, wa ḍa` `annī bihā wizrā, waj`alhā lī `indaka dhukhrā, wa taqabbalhā minnī kamā taqabbaltahā min `abdika Dāwūd.",
         "O Allah, write a reward for me with You because of it, remove a burden of sin from me because of it, keep it as a treasure for me with You, and accept it from me as You accepted it from Your servant Dawud.",
         "Ae Allah, is sajde ki wajah se mere liye Apne paas ajr likh de, is ki wajah se mujh se gunah ka bojh hata de, ise mere liye Apne paas zakheera bana de, aur ise mujh se qabool farma jaise Tu ne Apne bande Dawood se qabool farmaya.", "1", "At-Tirmidhi; Al-Hakim (Hisn al-Muslim 51)"),
    ],
    faqs=[("How many verses of sajdah are in the Quran?", "Most printed copies used in Pakistan and the rest of South Asia mark 14 verses of sajdah, and the sign appears in the margin next to each one."),
          ("Do I need wudu for Sajda-e-Tilawat?", "Most scholars say you should be in wudu and face the qiblah, as for namaz. If you cannot do it at once, you can make the sajda later."),
          ("What if I forget the dua?", "Saying Subhana Rabbiyal A'la three times is enough. The duas on this page are extra Sunnah words you can add.")],
)

PAGES_A["khana-khane-ki-dua"] = dict(
    date=D, cat="daily kids", short="الطَّعَام",
    title="Khana Khane ki Dua: Before and After Eating Duas with Meaning",
    desc="Khana khane se pehle aur baad ki dua: Bismillah, what to say if you forget it, Alhamdulillahil-ladhi at'amani hadha, and the guest's dua for the host, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Khana Khane ki Dua <span class="gold">(Before and After Eating)</span>', ar_title="بِسْمِ اللَّه",
    eyebrow="Duas for Every Meal", card="Before eating, after eating and for your host.",
    intro=("Every meal is a blessing from Allah, and the Sunnah gives us words for the start and the end of it. "
           "Begin with Bismillah, and if you forget, say the words for remembering it in the middle of the meal. "
           "When you finish, thank Allah with one of the duas after eating, and when someone feeds you, make dua for them too. "
           f"These are some of the first duas children learn; you will also find them with other daily duas on {LD('daily-duas-for-kids', 'daily duas for kids')}."),
    items=[
        ("Before eating", ("H", 178, 5, 6), "Bismillāh.", "In the name of Allah.", "Allah ke naam se.", "", "Abu Dawud; At-Tirmidhi (Hisn al-Muslim 178)"),
        ("If you forgot Bismillah at the start", ("H", 178, 12, 16), "Bismillāhi fī awwalihī wa ākhirih.", "In the name of Allah, at its beginning and its end.", "Allah ke naam se, is ke shuru mein bhi aur aakhir mein bhi.", "", "Abu Dawud; At-Tirmidhi (Hisn al-Muslim 178)"),
        ("When Allah gives you food", ("H", 179, 5, 11), "Allāhumma bārik lanā fīhi wa aṭ`imnā khayran minh.", "O Allah, bless it for us and feed us with what is better than it.", "Ae Allah, hamare liye is mein barkat de aur hamein is se behtar khila.", "", "At-Tirmidhi (Hisn al-Muslim 179)"),
        ("When drinking milk", ("H", 179, 17, 22), "Allāhumma bārik lanā fīhi wa zidnā minh.", "O Allah, bless it for us and give us more of it.", "Ae Allah, hamare liye is mein barkat de aur hamein yeh aur zyada de.", "", "At-Tirmidhi (Hisn al-Muslim 179)"),
        ("After eating", ("H", 180), "Alḥamdu lillāhil-ladhī aṭ`amanī hādhā wa razaqanīhi min ghayri ḥawlin minnī wa lā quwwah.",
         "All praise is for Allah, who fed me this and gave it to me without any power or strength of mine.", "Tamam tareefein Allah ke liye hain jis ne mujhe yeh khilaya aur mujhe yeh ata kiya, baghair meri kisi taaqat aur quwwat ke.", "", "At-Tirmidhi; Abu Dawud; Ibn Majah (Hisn al-Muslim 180)"),
        ("After eating (praise without end)", ("H", 181), "Alḥamdu lillāhi ḥamdan kathīran ṭayyiban mubārakan fīh, ghayra (makfiyyin wa lā) muwadda`in wa lā mustaghnan `anhu Rabbanā.",
         "All praise is for Allah, abundant, pure and blessed praise; praise that is never enough, never abandoned and never done without, our Lord.", "Tamam tareef Allah ke liye hai, bahut zyada, paakeeza aur barkat wali; aisi tareef jo kabhi kaafi nahin hoti, na chhodi jaati hai, na us se be-niyaz hua jaata hai, ae hamare Rab.", "", "Sahih al-Bukhari (Hisn al-Muslim 181)"),
        ("The guest's dua for the host", ("H", 182), "Allāhumma bārik lahum fīmā razaqtahum, waghfir lahum warḥamhum.",
         "O Allah, bless them in what You have provided for them, forgive them and have mercy on them.", "Ae Allah, jo rizq Tu ne inhein diya hai us mein barkat de, inhein maaf farma aur in par reham farma.", "", "Sahih Muslim (Hisn al-Muslim 182)"),
        ("For someone who gives you food or drink", ("H", 183), "Allāhumma aṭ`im man aṭ`amanī wasqi man saqānī.",
         "O Allah, feed the one who fed me and give drink to the one who gave me drink.", "Ae Allah, jis ne mujhe khilaya use khila, aur jis ne mujhe pilaya use pila.", "", "Sahih Muslim (Hisn al-Muslim 183)"),
    ],
    faqs=[("What is the dua before eating?", "Simply say Bismillah. If you forget at the start, say Bismillahi fi awwalihi wa akhirihi when you remember."),
          ("What is the dua after eating?", "Alhamdulillahil-ladhi at'amani hadha wa razaqanihi min ghayri hawlin minni wa la quwwah. The Prophet, peace be upon him, said past sins are forgiven for the one who says it (At-Tirmidhi)."),
          ("How do I teach my child the eating duas?", f"Say them aloud together at every meal; children learn them within days. Our {L('online-islamic-studies/', 'Islamic studies classes')} also teach them with meaning.")],
)

PAGES_A["toilet-ki-dua"] = dict(
    date=D, updated="2026-12-25", cat="daily kids", short="الخَلَاء",
    title="Toilet ki Dua: Bathroom Jane aur Nikalne ki Dua with Meaning",
    desc="The dua before entering the toilet (Allahumma inni a'udhu bika minal khubuthi wal khaba'ith) and after leaving it (Ghufranak), with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Toilet ki Dua <span class="gold">(Entering and Leaving the Bathroom)</span>', ar_title="غُفْرَانَك",
    eyebrow="Two Short Daily Duas", card="Before entering and after leaving the bathroom.",
    intro=("Toilet ki dua is two short duas from the Sunnah: one said at the door before going in, asking Allah's protection, and one said after coming out, asking His forgiveness. "
           "The Prophet, peace be upon him, said both, and both are reported in authentic hadith. "
           "They take a few seconds, and because we use the bathroom several times a day, they are among the first duas children learn. "
           "Below are both duas with their Arabic, meaning and exact references, followed by the etiquette that goes with them, simple ways to teach them to children and the mistakes people often make."),
    items=[
        ("Before entering the toilet", "(بِسْمِ اللَّهِ) اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْخُبُثِ وَالْخَبَائِثِ", "(Bismillāh) Allāhumma innī a`ūdhu bika minal-khubuthi wal-khabā'ith.",
         "(In the name of Allah.) O Allah, I seek Your protection from every evil and from evil beings.", "(Allah ke naam se.) Ae Allah, main har buraai aur bure jinnaat se Teri panah mangta (ya mangti) hoon.", "",
         "Sahih al-Bukhari 142; Sahih Muslim 375 (Hisn al-Muslim 10). For the opening Bismillah, see the note below the duas."),
        ("After leaving the toilet", "غُفْرَانَكَ", "Ghufrānak.", "I ask for Your forgiveness.", "(Ae Allah) main Teri maghfirat mangta (ya mangti) hoon.", "",
         "Sunan Abi Dawud 30; Jami` at-Tirmidhi 7; Sunan Ibn Majah 300 (Hisn al-Muslim 11). Graded sahih."),
    ],
    guide=[
        ("Where These Duas Come From, and How Strong Each Narration Is",
         "<h3>The dua before entering</h3>"
         '<p><span class="dg-tag dg-sun">Authentic hadith</span>Anas ibn Malik reported that when the Prophet, peace be upon him, entered the toilet he would say: '
         "<em>Allahumma inni a'udhu bika minal-khubuthi wal-khaba'ith</em>. It is in both Sahih al-Bukhari (142) and Sahih Muslim (375), so its authenticity is not in question.</p>"
         "<p>The first of the two key words is read in two ways: <em>al-khubuth</em>, as in al-Bukhari's text, and <em>al-khubth</em>, as in Muslim's. "
         "Scholars explain the meaning either as protection from the male and female devils among the jinn, or as protection from evil and every evil thing. The translation above covers both.</p>"
         "<h3>Saying Bismillah first</h3>"
         '<p><span class="dg-tag dg-dif">Grading differs</span>Ali ibn Abi Talib reported that the Prophet, peace be upon him, said that the screen between the eyes of the jinn and the private parts of people, when one of them enters the toilet, is to say Bismillah '
         "(At-Tirmidhi 606; Ibn Majah 297). At-Tirmidhi himself said its chain is not very strong, and the Darussalam editions grade both copies weak. "
         "Al-Albani graded it sahih by its several chains taken together (Sahih al-Jami' 3611). Hisn al-Muslim also notes, citing Ibn Hajar's Fath al-Bari, that Sa'id ibn Mansur reported the Bismillah joined to this dua.</p>"
         '<div class="dg-note"><p><b>In practice:</b> the two duas on this page are the dua before entering, from Sahih al-Bukhari and Sahih Muslim, and Ghufranak after leaving. Saying Bismillah before the first one is a recommended practice, not part of the dua as it appears in the two Sahih collections, and the narration behind it is graded differently by scholars. That is why it is shown in brackets.</p></div>'
         "<h3>The dua after leaving</h3>"
         '<p><span class="dg-tag dg-sun">Authentic hadith</span>Aishah, may Allah be pleased with her, reported that when the Prophet, peace be upon him, came out of the toilet he would say: <em>Ghufranak</em> '
         "(Abu Dawud 30; At-Tirmidhi 7; Ibn Majah 300). At-Tirmidhi called it <em>hasan gharib</em>: good, but reaching him through only one route. "
         "Al-Albani graded it sahih, as does the Darussalam edition of At-Tirmidhi.</p>"
         "<p>A longer dua is also widely shared for leaving the toilet: <em>Alhamdulillahil-ladhi adhhaba 'annil-adha wa 'afani</em> (All praise is for Allah who took the harm away from me and gave me health). "
         "It is reported in Ibn Majah (301), but its chain is graded weak. Ghufranak is the one to learn and rely on.</p>"),
        ("Why Do We Say Ghufranak After the Toilet?",
         "<p>The hadith tells us what the Prophet, peace be upon him, said, but not why. Scholars have offered two explanations. They are their understanding, not words of the Prophet:</p>"
         "<ul><li><b>For the time Allah was not remembered.</b> We do not make dhikr aloud in the toilet, so on leaving we ask forgiveness for those minutes without His remembrance.</li>"
         "<li><b>For thanks we can never fully give.</b> Food nourished the body and the waste left it with ease. That is a great blessing, and we admit that we cannot thank Allah for it as He deserves, so we ask His forgiveness for falling short.</li></ul>"
         "<p>Either way, the lesson for a child is simple: even a small, everyday moment ends by turning back to Allah.</p>"),
        ("Toilet Etiquette: What Is Sunnah, What Is Recommended and Where Scholars Differ",
         "<p>Not every point of toilet etiquette has the same strength. Some come straight from authentic hadith, some are recommendations scholars drew from general principles, and on one point the schools of fiqh differ. The labels show which is which.</p>"
         '<ul><li><span class="dg-tag dg-sun">From hadith</span><b>Say the dua before you go in.</b> The hadith says he said it when he entered (al-Bukhari 142). Scholars understand this as just before going in, because Allah is not mentioned aloud inside.</li>'
         '<li><span class="dg-tag dg-sun">From hadith</span><b>The Prophet, peace be upon him, did not return a greeting while urinating.</b> A man passed by and greeted him with salam while he was urinating, and he did not return the greeting (Muslim 370). Scholars take from this that it is better to stay quiet and not remember Allah aloud while relieving yourself.</li>'
         '<li><span class="dg-tag dg-sun">From hadith</span><b>Clean yourself with the left hand, not the right.</b> The Prophet, peace be upon him, forbade cleaning the private parts with the right hand (al-Bukhari 153).</li>'
         '<li><span class="dg-tag dg-sun">From hadith</span><b>Take care with urine splashes.</b> The Prophet, peace be upon him, passed two graves whose occupants were being punished, and said one of them did not protect himself from his urine (al-Bukhari 216). Wash properly and keep your clothes clean, because a clean body and clean clothes are a condition of salah.</li>'
         '<li><span class="dg-tag dg-rec">Scholars recommend</span><b>Enter with the left foot and leave with the right.</b> No hadith names the feet for the toilet. Scholars took it from the Prophet\'s habit of starting with the right in good things (al-Bukhari 168, from Aishah) and using the left for the opposite. It is good manners, not an obligation.</li>'
         '<li><span class="dg-tag dg-rec">Scholars recommend</span><b>Leave anything with Allah\'s name or a Quran verse outside, or keep it covered,</b> such as a pendant with an ayah on it. The report that the Prophet took off his ring before entering is not reliable: Abu Dawud himself called it <em>munkar</em> (Abu Dawud 19). The recommendation rests on the general duty to respect Allah\'s name.</li>'
         '<li><span class="dg-tag dg-dif">Scholars differ</span><b>Facing the Qibla.</b> Abu Ayyub al-Ansari reported that the Prophet, peace be upon him, said that when you go out to relieve yourself in the open, do not face the Qibla or turn your back to it (al-Bukhari 144). '
         "Ibn Umar reported seeing the Prophet, peace be upon him, relieving himself on the roof of a house, facing Bayt al-Maqdis (al-Bukhari 145). In Madinah that meant his back was towards the Ka'bah. "
         "Because of these two hadith, the schools of fiqh differ on whether the prohibition also applies inside a building. Follow the view of your own school, or ask a qualified teacher.</li></ul>"
         '<div class="dg-note"><p><b>A practical tip:</b> "face east or west" was said to the people of Madinah, where the Qibla is to the south. Wherever you live, it simply means sitting sideways to the Qibla. If you are building or renovating a bathroom, setting the toilet sideways to the Qibla avoids the question altogether.</p></div>'),
        ("How to Teach Toilet Duas to Children",
         "<p>There is no fixed age to start. Children are ready at different times, and many families begin around potty training, because the duas fit a routine the child repeats every day. A few things make it easier:</p>"
         "<ol><li><b>Start with two words.</b> Teach Bismillah at the door and Ghufranak on the way out first. Once those are a habit, add the full dua a few words at a time.</li>"
         "<li><b>Say it together, out loud, at the door.</b> Children copy what they hear. Stop at the bathroom door, say it together, then go in. The door becomes the reminder.</li>"
         "<li><b>Put a small card outside the bathroom</b> at your child's eye level, with the Arabic, the transliteration and a simple picture. Outside, not inside, because the dua is said before entering.</li>"
         "<li><b>Explain it simply.</b> \"We ask Allah to keep us safe from anything bad\" is enough for a small child. There is no need to frighten them with stories about jinn.</li>"
         "<li><b>Teach the manners with the words:</b> clean with the left hand, wash with water, flush, wash hands, step out with the right foot and say Ghufranak.</li>"
         "<li><b>Remind gently when they forget, and praise them when they remember.</b> Keep it calm and positive; toilet time should never feel like a test.</li>"
         "<li><b>Boys and girls:</b> the Arabic is the same for everyone. In the Roman Urdu meaning, boys say \"mangta hoon\" and girls say \"mangti hoon\".</li></ol>"
         f"<p>For older children, the meaning matters as much as the words. Our {LD('daily-duas-for-kids', 'daily duas for kids')} page has the other short duas of the day, "
         f"and the {LD('wudu-and-masjid-duas', 'wudu duas')} often come next in a child's routine before salah. "
         f"If you would like a teacher to go through these with your child, our {L('online-quran-classes-for-kids/', 'Quran classes for kids')} and {L('online-islamic-studies/', 'Islamic studies classes')} include daily duas with meaning.</p>"),
        ("Common Mistakes With the Toilet Duas",
         "<ul><li><b>Saying the dua after stepping inside.</b> Say it before you enter. With a bathroom attached to a bedroom, say it at the bathroom door.</li>"
         "<li><b>Mispronouncing the words.</b> <em>Khubuth</em> starts with the throat letter kha (خ), not a plain k, and ends with tha (ث) as in \"think\", not s. "
         f"<em>Khaba'ith</em> has a small stop (hamza) before \"ith\". Our {L('resources/tajweed-rules/', 'tajweed rules guide')} is a good place to start on Arabic pronunciation.</li>"
         "<li><b>Thinking Ghufranak means \"thank you\".</b> It means \"I ask for Your forgiveness\".</li>"
         "<li><b>Teaching the weak longer dua as the Sunnah.</b> The narration of <em>Alhamdulillahil-ladhi adhhaba 'annil-adha wa 'afani</em> is weak, so teach Ghufranak as the dua for leaving and do not present the longer one as the Prophet's confirmed words.</li>"
         "<li><b>Chatting or taking phone calls while relieving yourself.</b> The Prophet, peace be upon him, did not return a greeting while urinating (Muslim 370), and scholars advise staying quiet at that time.</li>"
         "<li><b>Turning the left-foot manner into a duty.</b> It is good manners recommended by scholars. A child who forgets has not sinned; just remind them kindly.</li></ul>"),
    ],
    faqs=[("Should the toilet dua be said inside or outside?", "Say it before you enter, outside the door. Leaving the bathroom, say Ghufranak once you are outside."),
          ("Why do we say Ghufranak after the toilet?", "Scholars explain that we ask forgiveness for the time we could not remember Allah, and because we can never fully thank Allah for the body being relieved of what harms it. These are scholars' explanations; the hadith itself records the word, not the reason."),
          ("What about a bathroom attached to the bedroom?", "Say the dua just before stepping into the bathroom area, as you would for any toilet."),
          ("Is Bismillah part of the toilet dua?", "Not as the dua appears in Sahih al-Bukhari and Sahih Muslim. Saying Bismillah first is a recommended practice based on a hadith of Ali in At-Tirmidhi (606) and Ibn Majah (297). At-Tirmidhi said its chain is not strong and it is graded weak on sunnah.com, while al-Albani graded it sahih through its combined routes. That is why it is shown in brackets."),
          ("What if I forget the dua and I am already inside?", "Many scholars say not to say it aloud once you are inside, but you may say it in your heart. Next time, make a habit of pausing at the door.")],
)

PAGES_A["ghar-mein-dakhil-hone-ki-dua"] = dict(
    date=D, cat="daily kids", short="البَيْت",
    title="Ghar Mein Dakhil Hone aur Ghar Se Nikalne ki Dua with Meaning",
    desc="Duas for leaving the house (Bismillahi tawakkaltu alallah) and entering the house (Bismillahi walajna), with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Ghar ki Duain <span class="gold">(Leaving and Entering Home)</span>', ar_title="بِسْمِ اللَّهِ وَلَجْنَا",
    eyebrow="Every Time You Go Out or Come Home", card="Duas for leaving home and coming back.",
    intro=("Going out and coming home are two moments the Sunnah fills with remembrance. "
           "When you step out, say Bismillah and put your trust in Allah; the hadith says the one who says it is guided, protected and kept safe from Shaytan. "
           "When you come back, say Bismillah as you enter and greet your family with salam. "
           "These short duas are perfect for the school run: say them together at the door every morning and afternoon."),
    items=[
        ("When leaving home", ("H", 16), "Bismillāh, tawakkaltu `alallāh, wa lā ḥawla wa lā quwwata illā billāh.",
         "In the name of Allah. I put my trust in Allah, and there is no power and no strength except with Allah.", "Allah ke naam se, main ne Allah par bharosa kiya, aur Allah ke siwa na koi taaqat hai na quwwat.", "", "Abu Dawud; At-Tirmidhi (Hisn al-Muslim 16)"),
        ("When leaving home (protection)", ("H", 17), "Allāhumma innī a`ūdhu bika an aḍilla aw uḍall, aw azilla aw uzall, aw aẓlima aw uẓlam, aw ajhala aw yujhala `alayy.",
         "O Allah, I seek Your protection from going astray or being led astray, from slipping or being made to slip, from doing wrong or being wronged, and from acting foolishly or being treated foolishly.",
         "Ae Allah, main Teri panah mangta hoon ke main gumrah hoon ya gumrah kiya jaoon, phislun ya phislaya jaoon, zulm karun ya mujh par zulm ho, jahalat karun ya mere saath jahalat ki jaye.", "", "Abu Dawud; At-Tirmidhi; An-Nasa'i; Ibn Majah (Hisn al-Muslim 17)"),
        ("When entering home", ("H", 18, 0, 9), "Bismillāhi walajnā, wa bismillāhi kharajnā, wa `alallāhi Rabbinā tawakkalnā.",
         "In the name of Allah we enter, in the name of Allah we leave, and in Allah our Lord we put our trust. (Then greet your family with salam.)", "Allah ke naam se hum daakhil hue, Allah ke naam se hum nikle, aur apne Rab Allah par hum ne bharosa kiya. (Phir ghar walon ko salam karein.)", "", "Abu Dawud (Hisn al-Muslim 18)"),
    ],
    faqs=[("What is the reward of the dua for leaving home?", "The Prophet, peace be upon him, said that whoever says it is told: you are guided, you are taken care of and you are protected, and Shaytan moves away from him (Abu Dawud, At-Tirmidhi)."),
          ("What should I say when entering an empty house?", "Say Bismillah and the dua for entering, and greet with As-salamu alayna wa ala ibadillahis-salihin, as some companions did."),
          ("Can kids say these duas in Urdu?", "It is best to learn the Arabic words; children pick them up quickly by saying them at the door every day. Knowing the Urdu meaning helps them say it with feeling.")],
)

PAGES_A["barish-ki-dua"] = dict(
    date=D, cat="daily", short="المَطَر",
    title="Barish ki Dua: Duas for Rain, Thunder and Wind with Meaning",
    desc="Barish ki dua from the Sunnah: when it rains (Allahumma sayyiban nafi'a), asking for rain, too much rain, thunder and strong wind, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Barish ki Dua <span class="gold">(Duas for Rain)</span>', ar_title="صَيِّبًا نَافِعًا",
    eyebrow="Rain, Thunder and Wind", card="When it rains, for rain, for thunder and for wind.",
    intro=("Rain is a mercy from Allah, and the Prophet, peace be upon him, had words for every kind of weather. "
           "When it rains, ask for beneficial rain; after it, thank Allah for His favour. When rain is needed, ask Allah to send it, and when it is too much, ask Him to move it to the hills and valleys. "
           "There are also short duas for thunder and for strong wind. "
           "The time of rainfall is also a time when duas are accepted, so it is a good moment to ask Allah for your own needs."),
    items=[
        ("When it rains", ("H", 172), "Allāhumma ṣayyiban nāfi`ā.", "O Allah, let it be a beneficial rain.", "Ae Allah, ise faida dene wali barish bana.", "", "Sahih al-Bukhari (Hisn al-Muslim 172)"),
        ("After the rain", ("H", 173), "Muṭirnā bifaḍlillāhi wa raḥmatih.", "We have been given rain by the grace and mercy of Allah.", "Hum par Allah ke fazl aur Us ki rehmat se barish hui.", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 173)"),
        ("Asking for rain", ("H", 169), "Allāhummasqinā ghaythan mughīthan marī'an marī`ā, nāfi`an ghayra ḍārr, `ājilan ghayra ājil.",
         "O Allah, give us rain that brings relief, wholesome and plentiful, beneficial and not harmful, soon and not delayed.", "Ae Allah, hamein aisi barish ata farma jo madad karne wali ho, khushgawar aur sairab karne wali ho, faida dene wali ho nuqsan dene wali na ho, jaldi aane wali ho der se nahin.", "", "Abu Dawud (Hisn al-Muslim 169)"),
        ("Asking for rain (short)", ("H", 170), "Allāhumma aghithnā, Allāhumma aghithnā, Allāhumma aghithnā.", "O Allah, send us rain. O Allah, send us rain. O Allah, send us rain.", "Ae Allah, hum par barish barsa (teen martaba).", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 170)"),
        ("When rain is too much", ("H", 174), "Allāhumma ḥawālaynā wa lā `alaynā, Allāhumma `alal-ākāmi waẓ-ẓirāb, wa buṭūnil-awdiyah, wa manābitish-shajar.",
         "O Allah, around us and not on us. O Allah, on the hills and the high ground, in the valleys and where the trees grow.", "Ae Allah, hamare ird gird barsa, hum par nahin. Ae Allah, teelon aur oonchi jagahon par, waadiyon mein aur darakht ugne ki jagahon par barsa.", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 174)"),
        ("When you hear thunder", ("H", 168), "Subḥānal-ladhī yusabbiḥur-ra`du biḥamdihī wal-malā'ikatu min khīfatih.",
         "Glory be to the One whom the thunder glorifies with His praise, and the angels too, out of awe of Him.", "Paak hai woh zaat jis ki tasbeeh garaj Us ki tareef ke saath karti hai, aur farishte bhi Us ke khauf se.", "", "Muwatta Malik, from Abdullah ibn az-Zubayr (Hisn al-Muslim 168)"),
        ("When the wind is strong", ("H", 167), "Allāhumma innī as'aluka khayrahā wa khayra mā fīhā wa khayra mā ursilat bih, wa a`ūdhu bika min sharrihā wa sharri mā fīhā wa sharri mā ursilat bih.",
         "O Allah, I ask You for its good, the good within it and the good it was sent with, and I seek Your protection from its evil, the evil within it and the evil it was sent with.", "Ae Allah, main Tujh se is hawa ki bhalai, is mein jo hai us ki bhalai aur jis ke saath yeh bheji gayi us ki bhalai mangta hoon, aur is ki buraai, is mein jo hai us ki buraai aur jis ke saath yeh bheji gayi us ki buraai se Teri panah mangta hoon.", "", "Sahih Muslim; Sahih al-Bukhari (Hisn al-Muslim 167)"),
    ],
    faqs=[("What is the dua when it rains?", "Allahumma sayyiban nafi'a: O Allah, let it be a beneficial rain (Sahih al-Bukhari). After it, say Mutirna bifadlillahi wa rahmatih."),
          ("Is dua accepted during rain?", "There are reports that dua is accepted at the time of rainfall, so many scholars encourage making dua while it rains."),
          ("What should I say during a storm?", "Say the dua for strong wind on this page, and the dua for thunder when you hear it. Do not curse the wind, as the Prophet, peace be upon him, forbade it.")],
)

PAGES_A["chand-dekhne-ki-dua"] = dict(
    date=D, cat="life", short="الهِلَال",
    title="Chand Dekhne ki Dua (Dua on Seeing the New Moon) with Meaning",
    desc="Chand dekhne ki dua for every new Islamic month, including Ramadan and Eid: Allahu akbar, Allahumma ahillahu alaina bil amni wal iman, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Chand Dekhne ki Dua <span class="gold">(New Moon Dua)</span>', ar_title="أَهِلَّهُ عَلَيْنَا",
    eyebrow="At the Start of Every Islamic Month", card="The dua for the new crescent moon.",
    intro=("Each Islamic month begins with the sighting of the new crescent, the hilal. "
           "When the Prophet, peace be upon him, saw it, he said Allahu Akbar and asked Allah to bring the month with safety, faith, security and Islam. "
           "Families in Pakistan often go out together to look for the moon of Ramadan, Shawwal and Dhul Hijjah, which makes it a lovely moment to teach children this dua. "
           f"For the duas of fasting and Laylatul Qadr, see {LD('ramadan-duas', 'Ramadan duas')}."),
    items=[
        ("On seeing the new moon", ("H", 175), "Allāhu akbar, Allāhumma ahillahū `alaynā bil-amni wal-īmān, was-salāmati wal-islām, wat-tawfīqi limā tuḥibbu Rabbanā wa tarḍā, Rabbunā wa Rabbukallāh.",
         "Allah is the Greatest. O Allah, bring it upon us with security and faith, with safety and Islam, and with success in what You love and are pleased with, our Lord. Our Lord and your Lord (O moon) is Allah.",
         "Allah sab se bara hai. Ae Allah, is chand ko hum par aman aur imaan, salamati aur Islam ke saath, aur us kaam ki taufeeq ke saath tulu farma jo Tujhe pasand hai aur jis se Tu raazi ho, ae hamare Rab. (Ae chand) hamara aur tera Rab Allah hai.",
         "1", "At-Tirmidhi; Ad-Darimi (Hisn al-Muslim 175)"),
    ],
    faqs=[("Is this dua only for the Ramadan moon?", "No. It is for the new moon of every Islamic month: Muharram, Ramadan, Shawwal, Dhul Hijjah and all the others."),
          ("Should I face the moon when reading it?", "There is no fixed rule. Many people read it while looking at the crescent, but you can read it whenever you see or hear that the new moon has been sighted."),
          ("Is there a special dua for the Eid moon?", "The same new moon dua is read for Shawwal, the month of Eid ul Fitr, and for Dhul Hijjah.")],
)

PAGES_A["qarz-ki-dua"] = dict(
    date=D, cat="heart", short="الدَّيْن",
    title="Qarz Utarne ki Dua (Dua for Debt Relief) with Meaning",
    desc="Qarz se nijat ki dua from the Sunnah: Allahummakfini bihalalika an haramik and protection from the burden of debt, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Qarz Utarne ki Dua <span class="gold">(Dua for Debt)</span>', ar_title="اكْفِنِي بِحَلَالِكَ",
    eyebrow="When Debt Weighs on You", card="Duas for paying off debt and for the lender.",
    intro=("Debt can weigh heavily on the heart. The Prophet, peace be upon him, sought Allah's protection from the burden of debt and taught a dua that Ali, may Allah be pleased with him, said would settle a debt even as large as a mountain. "
           "Read these duas regularly, especially after the five prayers, alongside honest effort to repay. "
           "When someone lends you money and you return it, the Sunnah is to thank them with the dua below. "
           f"For general worry and stress, see {LD('duas-for-anxiety', 'duas for anxiety')}."),
    items=[
        ("For paying off debt", ("H", 136), "Allāhummakfinī biḥalālika `an ḥarāmik, wa aghninī bifaḍlika `amman siwāk.",
         "O Allah, let what You have made lawful be enough for me instead of what You have forbidden, and by Your grace make me free of need of anyone but You.",
         "Ae Allah, Apne halal ke zariye mujhe haram se bacha kar kaafi ho ja, aur Apne fazl se mujhe Apne siwa har kisi se be-niyaz kar de.", "", "At-Tirmidhi (Hisn al-Muslim 136)"),
        ("Protection from the burden of debt", ("H", 137), "Allāhumma innī a`ūdhu bika minal-hammi wal-ḥazan, wal-`ajzi wal-kasal, wal-bukhli wal-jubn, wa ḍala`id-dayni wa ghalabatir-rijāl.",
         "O Allah, I seek Your protection from worry and grief, from weakness and laziness, from miserliness and cowardice, and from the burden of debt and being overpowered by people.",
         "Ae Allah, main Teri panah mangta hoon fikr aur gham se, aajzi aur susti se, kanjoosi aur buzdili se, aur qarz ke bojh aur logon ke ghalbe se.", "", "Sahih al-Bukhari (Hisn al-Muslim 137)"),
        ("When repaying a loan (for the lender)", ("H", 202), "Bārakallāhu laka fī ahlika wa mālik, innamā jazā'us-salafil-ḥamdu wal-adā'.",
         "May Allah bless you in your family and your wealth. The reward for a loan is thanks and repayment.", "Allah aap ke ghar walon aur aap ke maal mein barkat de. Qarz ka badla shukriya aur adaigi hi hai.", "", "An-Nasa'i; Ibn Majah (Hisn al-Muslim 202)"),
    ],
    faqs=[("Which dua is best for getting out of debt?", "Allahummakfini bihalalika an haramik, wa aghnini bifadlika amman siwak. Ali said the Prophet, peace be upon him, taught it for a debt even as big as a mountain (At-Tirmidhi)."),
          ("How many times should I read the debt dua?", "No number is fixed. Read it often, for example after every prayer and in the last part of the night, and keep making real efforts to repay."),
          ("Is there a dua for the person who lent me money?", "Yes. When you repay, say Barakallahu laka fi ahlika wa malik, innama jaza'us-salafil-hamdu wal-ada'.")],
)

PAGES_A["rizq-ki-dua"] = dict(
    date=D, cat="quran", short="الرِّزْق",
    title="Rizq ki Dua: Duas for Halal Provision from the Quran and Sunnah",
    desc="Rizq mein barkat ki dua: Rabbi inni lima anzalta ilayya min khairin faqir, Warzuqna wa anta khairur raziqin and more, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Rizq ki Dua <span class="gold">(Duas for Provision)</span>', ar_title="الرِّزْق",
    eyebrow="For Halal and Blessed Provision", card="Quran and Sunnah duas for halal rizq.",
    intro=("Rizq is everything Allah provides: food, money, health, knowledge and family. "
           "Prophet Musa, peace be upon him, alone and hungry in Madyan, made the short dua below, and Allah opened the way for him that same day. "
           "Together with the duas of the Sunnah, these words ask Allah for halal provision with barakah and for freedom from needing people. "
           "Read them with effort and trust: work hard, stay away from haram, and leave the result to Allah."),
    items=[
        ("The dua of Prophet Musa", ("Q", 28, 24, 7, None), "Rabbi innī limā anzalta ilayya min khayrin faqīr.",
         "My Lord, I am truly in need of whatever good You send down to me.", "Ae mere Rab, jo bhi bhalai Tu meri taraf utaare main us ka mohtaj hoon.", "", "Quran 28:24"),
        ("Provide for us, You are the best provider", ("Q", 5, 114, 18, None), "Warzuqnā wa Anta khayrur-rāziqīn.",
         "And provide for us; You are the best of providers.", "Aur hamein rizq ata farma, aur Tu sab se behtar rizq dene wala hai.", "", "Quran 5:114"),
        ("Halal enough to free me from haram", ("H", 136), "Allāhummakfinī biḥalālika `an ḥarāmik, wa aghninī bifaḍlika `amman siwāk.",
         "O Allah, let what You have made lawful be enough for me instead of what You have forbidden, and by Your grace make me free of need of anyone but You.",
         "Ae Allah, Apne halal ke zariye mujhe haram se bacha kar kaafi ho ja, aur Apne fazl se mujhe Apne siwa har kisi se be-niyaz kar de.", "", "At-Tirmidhi (Hisn al-Muslim 136)"),
        ("Good in this world and the next", ("Q", 2, 201, 3, None), "Rabbanā ātinā fid-dunyā ḥasanatan wa fil-ākhirati ḥasanatan wa qinā `adhāban-nār.",
         "Our Lord, give us good in this world and good in the Hereafter, and protect us from the punishment of the Fire.", "Ae hamare Rab, hamein duniya mein bhi bhalai de aur aakhirat mein bhi bhalai de, aur hamein aag ke azaab se bacha.", "", "Quran 2:201"),
        ("The words the Prophet taught for one's own needs", ("H", 262, 48, 53), "Allāhummaghfir lī, warḥamnī, wahdinī, warzuqnī.",
         "O Allah, forgive me, have mercy on me, guide me and provide for me.", "Ae Allah, mujhe maaf farma, mujh par reham farma, mujhe hidayat de aur mujhe rizq ata farma.", "", "Sahih Muslim (Hisn al-Muslim 262)"),
    ],
    faqs=[("Which dua is best for rizq?", "Rabbi inni lima anzalta ilayya min khairin faqir, the dua of Prophet Musa, is short and powerful. Allahummakfini bihalalika an haramik asks for halal that is enough."),
          ("Does istighfar increase rizq?", "Yes. In Surah Nuh (71:10-12), seeking Allah's forgiveness is linked to rain, wealth and children, so many scholars advise much istighfar for provision."),
          ("Is there a set number for the rizq dua?", "No number is fixed in the Quran or Sunnah. Read these duas often, especially after namaz and in the last part of the night.")],
)


ORDER_A = list(PAGES_A)
