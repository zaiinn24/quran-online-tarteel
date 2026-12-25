# -*- coding: utf-8 -*-
"""New dua pages (part B: family, occasions, protection, manners). Same sources and rules as duas_new_a.py."""

D = "2026-12-07"
L = lambda h, t: f'<a href="../../{h}" class="in-link">{t}</a>'
LD = lambda h, t: f'<a href="../{h}/" class="in-link">{t}</a>'

PAGES_B = {}

PAGES_B["aulad-ki-dua"] = dict(
    date=D, cat="quran life", short="الذُّرِّيَّة",
    title="Aulad ki Dua: Duas for Children and Pious Offspring (Quran & Sunnah)",
    desc="Nek aulad ki dua from the Quran: Rabbi hab li min ladunka dhurriyyatan tayyibah, Rabbana hab lana min azwajina, plus the Sunnah dua to protect children and congratulate new parents, with meaning in English and Roman Urdu.",
    h1='Aulad ki Dua <span class="gold">(Duas for Children)</span>', ar_title="ذُرِّيَّةً طَيِّبَةً",
    eyebrow="For Children and Pious Offspring", card="Quran duas for children, their protection and new parents.",
    intro=("The Quran records the duas of prophets who longed for children and for their children to be righteous: Zakariyya, Ibrahim and the servants of the Most Merciful. "
           "These are the best words for couples hoping for a child and for parents praying for the children they already have. "
           "The Sunnah adds a dua of protection the Prophet, peace be upon him, read over his grandsons al-Hasan and al-Husayn, and words to congratulate new parents. "
           f"For duas for parents, see {LD('walidain-ki-dua', 'walidain ki dua')}."),
    items=[
        ("For pious children (dua of Zakariyya)", ("Q", 3, 38, 5, None), "Rabbi hab lī min ladunka dhurriyyatan ṭayyibah, innaka samī`ud-du`ā'.",
         "My Lord, grant me from Yourself good, pure offspring. You hear every prayer.", "Ae mere Rab, mujhe Apni taraf se paakeeza aulad ata farma, beshak Tu dua sunne wala hai.", "", "Quran 3:38"),
        ("Do not leave me alone (Zakariyya)", ("Q", 21, 89, 4, None), "Rabbi lā tadharnī fardan wa Anta khayrul-wārithīn.",
         "My Lord, do not leave me alone without heirs, and You are the best of inheritors.", "Ae mere Rab, mujhe akela na chhor, aur Tu sab se behtar waris hai.", "", "Quran 21:89"),
        ("For a righteous child (dua of Ibrahim)", ("Q", 37, 100), "Rabbi hab lī minaṣ-ṣāliḥīn.", "My Lord, grant me a child from among the righteous.", "Ae mere Rab, mujhe nek aulad ata farma.", "", "Quran 37:100"),
        ("Coolness of our eyes", ("Q", 25, 74, 2, None), "Rabbanā hab lanā min azwājinā wa dhurriyyātinā qurrata a`yunin waj`alnā lil-muttaqīna imāmā.",
         "Our Lord, grant us from our spouses and children the coolness of our eyes, and make us leaders of the God-fearing.", "Ae hamare Rab, hamein hamari biwiyon aur aulad se aankhon ki thandak ata farma aur hamein parhezgaron ka imam bana.", "", "Quran 25:74"),
        ("Keep me and my children praying", ("Q", 14, 40), "Rabbij`alnī muqīmaṣ-ṣalāti wa min dhurriyyatī, Rabbanā wa taqabbal du`ā'.",
         "My Lord, make me steadfast in prayer, and my children too. Our Lord, accept my prayer.", "Ae mere Rab, mujhe aur meri aulad ko namaz qaim karne wala bana. Ae hamare Rab, meri dua qabool farma.", "", "Quran 14:40"),
        ("Protection for children", ("H", 146, 13, 24), "U`īdhukumā bikalimātillāhit-tāmmah, min kulli shayṭānin wa hāmmah, wa min kulli `aynin lāmmah.",
         "I place you both under the protection of Allah's perfect words from every devil and harmful creature, and from every evil eye.", "Main tum dono ko Allah ke kaamil kalimaat ki panah mein deta hoon har shaitan aur zehreele jaanwar se, aur har lagne wali nazar se.", "", "Sahih al-Bukhari (Hisn al-Muslim 146)"),
        ("Congratulating new parents", ("H", 145, 0, 11), "Bārakallāhu laka fil-mawhūbi lak, wa shakartal-wāhib, wa balagha ashuddah, wa ruziqta birrah.",
         "May Allah bless you in the gift He has given you; may you thank the Giver; may the child reach full strength and may you be granted the child's kindness.", "Allah aap ko is ata kiye gaye bachay mein barkat de, aap dene wale ka shukr ada karein, bacha jawani ko pohanche aur aap ko us ki neki naseeb ho.", "", "Reported from al-Hasan al-Basri (Hisn al-Muslim 145)"),
    ],
    faqs=[("Which dua is best for having children?", "Rabbi hab li min ladunka dhurriyyatan tayyibah (3:38) and Rabbi hab li minas-salihin (37:100) are the duas of prophets for children. Read them with istighfar, patience and trust in Allah."),
          ("Which dua protects children from the evil eye?", f"U'idhukuma bikalimatillahit-tammah, which the Prophet, peace be upon him, read over al-Hasan and al-Husayn. For one child say U'idhuka. See also {LD('nazar-ki-dua', 'nazar ki dua')}."),
          ("What should I say to new parents?", "Barakallahu laka fil-mawhubi lak, and the parents can reply: Barakallahu laka wa baraka alayk, wa jazakallahu khayra.")],
)

PAGES_B["walidain-ki-dua"] = dict(
    date=D, cat="quran", short="الوَالِدَيْن",
    title="Walidain ki Dua: Rabbirhamhuma Kama Rabbayani Saghira and More",
    desc="Duas for parents from the Quran: Rabbirhamhuma kama rabbayani saghira, Rabbighfir li wa liwalidayya and the dua of thanks for parents, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Walidain ki Dua <span class="gold">(Duas for Parents)</span>', ar_title="ارْحَمْهُمَا",
    eyebrow="For Mother and Father", card="Quran duas for living and departed parents.",
    intro=("Allah tells us in the Quran to lower the wing of humility to our parents and to pray for them. "
           "The duas below are taken directly from the Quran: the famous Rabbirhamhuma kama rabbayani saghira, the duas of Ibrahim and Nuh for their parents, and the dua of thanks a believer makes on reaching maturity. "
           "They can be read for parents who are alive and for those who have passed away. "
           "Teaching children these words early is one of the most beautiful gifts parents can give themselves."),
    items=[
        ("Have mercy on them (Rabbirhamhuma)", ("Q", 17, 24, 7, None), "Rabbirḥamhumā kamā rabbayānī ṣaghīrā.",
         "My Lord, have mercy on them both as they raised me when I was small.", "Ae mere Rab, in dono par reham farma jaise inhon ne mujhe bachpan mein paala.", "", "Quran 17:24"),
        ("Forgive me and my parents (dua of Ibrahim)", ("Q", 14, 41), "Rabbanaghfir lī wa liwālidayya wa lil-mu'minīna yawma yaqūmul-ḥisāb.",
         "Our Lord, forgive me, my parents and the believers on the Day the reckoning takes place.", "Ae hamare Rab, mujhe, mere walidain ko aur tamam momino ko us din bakhsh de jis din hisaab qaim hoga.", "", "Quran 14:41"),
        ("Forgive me, my parents and my household (dua of Nuh)", ("Q", 71, 28, 0, 9), "Rabbighfir lī wa liwālidayya wa liman dakhala baytiya mu'minan wa lil-mu'minīna wal-mu'mināt.",
         "My Lord, forgive me, my parents, whoever enters my home as a believer, and all believing men and women.", "Ae mere Rab, mujhe, mere walidain ko, jo bhi imaan ke saath mere ghar mein daakhil ho us ko, aur tamam momin mardon aur auraton ko bakhsh de.", "", "Quran 71:28"),
        ("Thanks for the blessings on me and my parents", ("Q", 46, 15, 21, None), "Rabbi awzi`nī an ashkura ni`matakal-latī an`amta `alayya wa `alā wālidayya wa an a`mala ṣāliḥan tarḍāhu wa aṣliḥ lī fī dhurriyyatī, innī tubtu ilayka wa innī minal-muslimīn.",
         "My Lord, inspire me to thank You for the blessings You gave me and my parents, to do good deeds that please You, and make my children righteous for me. I turn to You in repentance and I am one of those who submit.", "Ae mere Rab, mujhe taufeeq de ke main Teri un ne'maton ka shukr ada karun jo Tu ne mujh par aur mere walidain par keen, aur aise nek amal karun jin se Tu raazi ho, aur meri aulad ko mere liye nek bana. Main Teri taraf rujoo karta hoon aur main farmanbardaron mein se hoon.", "", "Quran 46:15"),
    ],
    faqs=[("What is the most famous dua for parents?", "Rabbirhamhuma kama rabbayani saghira from Surah Al-Isra (17:24): My Lord, have mercy on them as they raised me when I was small."),
          ("Can I read these duas for parents who have died?", "Yes. Praying for deceased parents is one of the deeds that benefit them, and the Prophet, peace be upon him, mentioned a righteous child who prays for them among the deeds that continue after death (Sahih Muslim)."),
          ("When should I read the dua for parents?", "Any time: after every namaz, in sajda, and in the last part of the night. Many families read Rabbighfir li wa liwalidayya after every prayer.")],
)

PAGES_B["ilm-aur-imtihan-ki-dua"] = dict(
    date=D, cat="quran kids", short="العِلْم",
    title="Dua for Exams and Knowledge: Rabbi Zidni Ilma and Rabbishrahli Sadri",
    desc="Imtihan ki dua and ilm ki dua for students: Rabbi zidni ilma, Rabbishrahli sadri wa yassirli amri, and Allahumma la sahla illa ma ja'altahu sahla, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Dua for Exams <span class="gold">and Knowledge</span>', ar_title="رَبِّ زِدْنِي عِلْمًا",
    eyebrow="For Students of Every Age", card="Duas before studying, exams and difficult tasks.",
    intro=("Before an exam, a presentation or a hard lesson, these are the duas to read. "
           "Rabbi zidni ilma is the only time in the Quran that Allah told His Prophet to ask for more of something. "
           "Rabbishrahli sadri is the dua of Prophet Musa before he faced Pharaoh, asking for an open heart, an easy task and clear speech. "
           "The Sunnah adds a dua for anything that feels hard. Read them, then revise well, sleep enough and trust Allah with the result."),
    items=[
        ("Increase me in knowledge", ("Q", 20, 114, 14, None), "Rabbi zidnī `ilmā.", "My Lord, increase me in knowledge.", "Ae mere Rab, mere ilm mein izafa farma.", "", "Quran 20:114"),
        ("Open my heart, ease my task (dua of Musa)", [("Q", 20, 25, 1, None), ("Q", 20, 26), ("Q", 20, 27), ("Q", 20, 28)], "Rabbishraḥ lī ṣadrī, wa yassir lī amrī, waḥlul `uqdatan min lisānī, yafqahū qawlī.",
         "My Lord, open my heart for me, make my task easy for me, and untie the knot from my tongue so they understand what I say.", "Ae mere Rab, mera seena khol de, mera kaam aasaan kar de, aur meri zubaan ki girah khol de taake log meri baat samajh sakein.", "", "Quran 20:25-28"),
        ("When something feels difficult", ("H", 139), "Allāhumma lā sahla illā mā ja`altahū sahlā, wa Anta taj`alul-ḥazna idhā shi'ta sahlā.",
         "O Allah, nothing is easy except what You make easy, and You make the difficult easy if You will.", "Ae Allah, koi kaam aasaan nahin siwaye us ke jise Tu aasaan kar de, aur Tu jab chahe mushkil ko aasaan kar deta hai.", "", "Ibn Hibban (Hisn al-Muslim 139)"),
        ("Asking for help to remember and thank", ("H", 59), "Allāhumma a`innī `alā dhikrika wa shukrika wa ḥusni `ibādatik.",
         "O Allah, help me to remember You, to thank You and to worship You well.", "Ae Allah, Apne zikr, Apne shukr aur Apni behtareen ibadat par meri madad farma.", "", "Abu Dawud; An-Nasa'i (Hisn al-Muslim 59)"),
    ],
    faqs=[("Which dua should I read before an exam?", "Rabbishrahli sadri wa yassirli amri wahlul uqdatan min lisani yafqahu qawli, and Allahumma la sahla illa ma ja'altahu sahla. Add Rabbi zidni ilma while studying."),
          ("Is there a dua for memory?", "Rabbi zidni ilma is the Quranic dua for knowledge. Regular revision, enough sleep and staying away from sins are also counted by scholars as helps for memory."),
          ("Can young children read these duas?", f"Yes. Rabbi zidni ilma is short enough for a 4 year old. Our teachers include these duas in our {L('online-islamic-studies/', 'Islamic studies classes')} for kids.")],
)

PAGES_B["nazar-ki-dua"] = dict(
    date=D, cat="heart kids", short="العَيْن",
    title="Nazar ki Dua: Evil Eye Protection Duas from the Quran and Sunnah",
    desc="Nazar se bachne ki dua: the Sunnah dua for children's protection, what to say so you do not give the evil eye (Barakallah), and the Mu'awwidhatayn, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Nazar ki Dua <span class="gold">(Evil Eye Protection)</span>', ar_title="العَيْنُ حَقٌّ",
    eyebrow="The Evil Eye Is Real", card="Protection from nazar for you and your children.",
    intro=("The Prophet, peace be upon him, said the evil eye is real. The Sunnah protects us in two ways: by seeking Allah's protection for ourselves and our children, and by saying Barakallah or Masha'Allah when we admire something so that our own eye does not harm it. "
           "The best protection is the daily adhkar: Ayatul Kursi and the last three surahs in the morning, evening and before sleep. "
           f"These are on {LD('morning-evening-azkar', 'morning and evening azkar')} and {LD('ayatul-kursi-and-4-quls', 'Ayatul Kursi and the 4 Quls')}."),
    items=[
        ("Protection for children from nazar", ("H", 146, 13, 24), "U`īdhukumā bikalimātillāhit-tāmmah, min kulli shayṭānin wa hāmmah, wa min kulli `aynin lāmmah.",
         "I place you both under the protection of Allah's perfect words from every devil and harmful creature, and from every evil eye. (For one child: U`īdhuka; for a girl: U`īdhuki.)",
         "Main tum dono ko Allah ke kaamil kalimaat ki panah mein deta hoon har shaitan aur zehreele jaanwar se, aur har lagne wali nazar se. (Ek bachay ke liye U'eedhuka, bachi ke liye U'eedhuki kahein.)", "", "Sahih al-Bukhari (Hisn al-Muslim 146)"),
        ("When you admire something (so you do not give nazar)", ("H", 145, 0, 2), "Bārakallāhu lak. (Pray for barakah in what you admire, for example: Allāhumma bārik fīh.)",
         "When you see something you like in your brother, yourself or your property, pray for barakah in it, for the evil eye is real.", "Jab apne bhai mein, khud mein ya apne maal mein koi achhi cheez dekhein to us ke liye barkat ki dua karein, kyunke nazar haq hai.", "", "Ahmad; Ibn Majah; Malik (Hisn al-Muslim 244)"),
        ("Seeking refuge from every evil", ("H", 247), "A`ūdhu bikalimātillāhit-tāmmātil-latī lā yujāwizuhunna barrun wa lā fājir, min sharri mā khalaqa wa bara'a wa dhara', wa min sharri mā yanzilu minas-samā', wa min sharri mā ya`ruju fīhā, wa min sharri mā dhara'a fil-arḍ, wa min sharri mā yakhruju minhā, wa min sharri fitanil-layli wan-nahār, wa min sharri kulli ṭāriqin illā ṭāriqan yaṭruqu bikhayrin yā Raḥmān.",
         "I seek protection in Allah's perfect words, which no good or wicked person can go beyond, from the evil of what He created, made and spread; from the evil of what comes down from the sky and what rises up to it; from the evil of what He spread on the earth and what comes out of it; from the evil of the trials of night and day; and from the evil of every visitor except one who comes with good, O Most Merciful.",
         "Main Allah ke un kaamil kalimaat ki panah mangta hoon jin se na koi nek aage barh sakta hai na bura: us ki buraai se jo Us ne paida kiya, banaya aur phailaya; us ki buraai se jo aasmaan se utarta hai aur jo us mein charhta hai; us ki buraai se jo zameen mein phailaya aur jo us se nikalta hai; raat aur din ke fitnon ki buraai se; aur har raat ko aane wale ki buraai se siwaye us ke jo bhalai le kar aaye, ae Rahman.", "", "Ahmad (Hisn al-Muslim 247)"),
        ("Surah Al-Falaq and Surah An-Nas", [("S", 113), ("S", 114)], "Qul a`ūdhu bi Rabbil-falaq… Qul a`ūdhu bi Rabbin-nās… (read both surahs in full)",
         "Say: I seek refuge in the Lord of the daybreak from the evil of what He created, the darkness, those who blow on knots and the envier when he envies. Say: I seek refuge in the Lord, King and God of mankind from the whispering one who withdraws.",
         "Kaho: main subah ke Rab ki panah mangta hoon har makhlooq ki buraai se, andhere se, girahon mein phoonkne walon se aur hasad karne wale se jab woh hasad kare. Kaho: main insanon ke Rab, Badshah aur Mabood ki panah mangta hoon waswasa daal kar chhup jaane wale se.", "3", "Quran 113 and 114; read three times morning and evening (Abu Dawud, At-Tirmidhi)"),
    ],
    faqs=[("What is the best dua against the evil eye?", "The last two surahs of the Quran (Al-Falaq and An-Nas), Ayatul Kursi, and the morning and evening adhkar. For children, the Prophet's dua U'idhukuma bikalimatillahit-tammah."),
          ("What should I say so I don't give someone nazar?", "When you admire something, say Barakallahu fik or Allahumma barik fih, or Masha'Allah, praying for barakah in it as the hadith teaches."),
          ("Is the evil eye mentioned in the hadith?", "Yes. The Prophet, peace be upon him, said: the evil eye is real (Sahih al-Bukhari, Sahih Muslim).")],
)

PAGES_B["hajj-umrah-duas"] = dict(
    date=D, cat="life", short="الحَجّ",
    title="Hajj and Umrah Duas: Talbiyah, Tawaf, Safa Marwa and Arafah",
    desc="Hajj and Umrah duas step by step: Labbaik Allahumma Labbaik (Talbiyah), the dua between the Yemeni corner and the Black Stone, at Safa and Marwa and on the Day of Arafah, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Hajj and Umrah Duas <span class="gold">(Talbiyah to Arafah)</span>', ar_title="لَبَّيْكَ",
    eyebrow="For Pilgrims and Those Preparing", card="Talbiyah, tawaf, Safa and Marwa, and Arafah.",
    intro=("These are the duas the Prophet, peace be upon him, said during Hajj and Umrah, in the order a pilgrim meets them: the Talbiyah after entering ihram, Allahu Akbar at the Black Stone, the dua between the Yemeni corner and the Black Stone, the words at Safa and Marwa, and the best dua of the Day of Arafah. "
           "Between these, pilgrims are free to ask Allah for anything in any language. "
           "Sisters preparing for Umrah often like to learn these with meaning before travelling, so the words come from the heart at the Kaaba."),
    items=[
        ("Talbiyah (after entering ihram)", ("H", 233), "Labbayka Allāhumma labbayk, labbayka lā sharīka laka labbayk, innal-ḥamda wan-ni`mata laka wal-mulk, lā sharīka lak.",
         "Here I am, O Allah, here I am. Here I am, You have no partner, here I am. All praise, all blessings and all sovereignty belong to You. You have no partner.", "Main haazir hoon, ae Allah, main haazir hoon. Main haazir hoon, Tera koi shareek nahin, main haazir hoon. Beshak tamam tareef, ne'mat aur badshahi Teri hai. Tera koi shareek nahin.", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 233)"),
        ("At the Black Stone (each round of tawaf)", ("H", 241), "Allāhu akbar.", "Allah is the Greatest. (Say it each time you pass the Black Stone, pointing towards it.)", "Allah sab se bara hai. (Har chakkar mein Hajr-e-Aswad ke saamne isharah karte hue kahein.)", "", "Sahih al-Bukhari (Hisn al-Muslim 234)"),
        ("Between the Yemeni corner and the Black Stone", ("H", 235), "Rabbanā ātinā fid-dunyā ḥasanatan wa fil-ākhirati ḥasanatan wa qinā `adhāban-nār.",
         "Our Lord, give us good in this world and good in the Hereafter, and protect us from the punishment of the Fire.", "Ae hamare Rab, hamein duniya mein bhi bhalai de aur aakhirat mein bhi bhalai de, aur hamein aag ke azaab se bacha.", "", "Abu Dawud (Hisn al-Muslim 235)"),
        ("On Safa and Marwa", ("H", 236, 34, 62), "Lā ilāha illallāhu waḥdahū lā sharīka lah, lahul-mulku wa lahul-ḥamdu wa huwa `alā kulli shay'in qadīr. Lā ilāha illallāhu waḥdah, anjaza wa`dah, wa naṣara `abdah, wa hazamal-aḥzāba waḥdah.",
         "There is no god but Allah alone, with no partner. His is the dominion and His is the praise, and He has power over everything. There is no god but Allah alone. He fulfilled His promise, helped His servant and defeated the confederates alone. (Say it three times, making dua in between, facing the Kaaba.)",
         "Allah ke siwa koi mabood nahin, woh akela hai, Us ka koi shareek nahin. Usi ki badshahi hai aur Usi ki tareef, aur woh har cheez par qadir hai. Allah ke siwa koi mabood nahin, woh akela hai; Us ne apna wada poora kiya, apne bande ki madad ki aur akele hi lashkaron ko shikast di. (Teen martaba, darmiyan mein dua karte hue, Kaaba ki taraf rukh kar ke.)", "3", "Sahih Muslim (Hisn al-Muslim 236)"),
        ("The best dua of the Day of Arafah", ("H", 237, 18, 34), "Lā ilāha illallāhu waḥdahū lā sharīka lah, lahul-mulku wa lahul-ḥamdu wa huwa `alā kulli shay'in qadīr.",
         "There is no god but Allah alone, with no partner. His is the dominion and His is the praise, and He has power over everything.", "Allah ke siwa koi mabood nahin, woh akela hai, Us ka koi shareek nahin. Usi ki badshahi hai aur Usi ki tareef, aur woh har cheez par qadir hai.", "", "At-Tirmidhi (Hisn al-Muslim 237)"),
    ],
    faqs=[("When do you start and stop the Talbiyah?", "Start it after making the intention and entering ihram. In Umrah, stop when you begin tawaf; in Hajj, continue until you throw the pebbles at Jamrat al-Aqabah on the day of Eid."),
          ("Is there a fixed dua for each round of tawaf?", "No. Apart from Allahu Akbar at the Black Stone and Rabbana atina between the Yemeni corner and the Black Stone, you may make any dua or recite Quran in tawaf."),
          ("Can women say the Talbiyah aloud?", "Women say the Talbiyah in a voice they can hear themselves, without raising it loudly in front of men, according to most scholars.")],
)

PAGES_B["qurbani-ki-dua"] = dict(
    date=D, cat="life", short="الأُضْحِيَة",
    title="Qurbani ki Dua: What to Say When Slaughtering for Eid ul Adha",
    desc="Qurbani ki dua from the Sunnah: Bismillahi wallahu akbar, Allahumma minka wa lak, Allahumma taqabbal minni, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Qurbani ki Dua <span class="gold">(Eid ul Adha)</span>', ar_title="اللَّهُ أَكْبَرُ",
    eyebrow="For Eid ul Adha", card="The words said at the time of sacrifice.",
    intro=("On Eid ul Adha, Muslims who can afford it sacrifice an animal in remembrance of Prophet Ibrahim's sacrifice. "
           "At the moment of slaughter, the Sunnah is to say Bismillahi wallahu akbar, and you may add Allahumma minka wa lak and ask Allah to accept it, naming the person on whose behalf it is offered. "
           "If someone else slaughters for you, it is good to be present and say these words with them. "
           "The Quranic dua of Ibrahim and Ismail, asking Allah to accept, is also lovely to read on this day."),
    items=[
        ("At the time of slaughter", ("H", 246), "Bismillāhi wallāhu akbar, (Allāhumma minka wa lak), Allāhumma taqabbal minnī.",
         "In the name of Allah, and Allah is the Greatest. (O Allah, it is from You and for You.) O Allah, accept it from me. (If it is for someone else, say: accept it from so-and-so.)", "Allah ke naam se, aur Allah sab se bara hai. (Ae Allah, yeh Teri taraf se hai aur Tere hi liye hai.) Ae Allah, ise mujh se qabool farma. (Kisi aur ki taraf se ho to us ka naam lein.)", "", "Sahih Muslim; Al-Bayhaqi (Hisn al-Muslim 246)"),
        ("Our Lord, accept from us (dua of Ibrahim and Ismail)", ("Q", 2, 127, 7, None), "Rabbanā taqabbal minnā, innaka Antas-Samī`ul-`Alīm.",
         "Our Lord, accept this from us. You are the All-Hearing, the All-Knowing.", "Ae hamare Rab, hum se qabool farma, beshak Tu sab kuch sunne wala, jaanne wala hai.", "", "Quran 2:127"),
    ],
    faqs=[("What is the dua for Qurbani?", "Bismillahi wallahu akbar at the moment of slaughter. You can add Allahumma minka wa lak, Allahumma taqabbal minni, or name the person the Qurbani is for."),
          ("Is there a long Qurbani dua before slaughter?", "Some people read Inni wajjahtu wajhiya before slaughter. The essential words in the Sunnah are Bismillahi wallahu akbar."),
          ("Can women do Qurbani or say the dua?", "Yes. A woman may slaughter her own animal or appoint someone, and she can say the dua herself or be present when it is said.")],
)

PAGES_B["bazar-jane-ki-dua"] = dict(
    date=D, cat="daily", short="السُّوق",
    title="Bazar Jane ki Dua (Dua for Entering the Market) with Meaning",
    desc="Bazar mein dakhil hone ki dua: La ilaha illallahu wahdahu la sharika lah... yuhyi wa yumit, with Arabic, transliteration, meaning in English and Roman Urdu, and its reward.",
    h1='Bazar Jane ki Dua <span class="gold">(Entering the Market)</span>', ar_title="السُّوق",
    eyebrow="Remembering Allah Where People Forget", card="The dua for markets and shopping malls.",
    intro=("Markets are busy places where people are absorbed in buying and selling, which is why remembering Allah there is especially loved. "
           "The Prophet, peace be upon him, taught a dua for entering the market and described a great reward for it. "
           "Today the same applies to shopping centres and malls: say it as you walk in. "
           "It is a short, powerful habit for anyone who shops for the family every week."),
    items=[
        ("On entering the market", ("H", 209), "Lā ilāha illallāhu waḥdahū lā sharīka lah, lahul-mulku wa lahul-ḥamd, yuḥyī wa yumītu wa huwa ḥayyun lā yamūt, biyadihil-khayr, wa huwa `alā kulli shay'in qadīr.",
         "There is no god but Allah alone, with no partner. His is the dominion and His is the praise. He gives life and causes death, and He is Ever-Living and never dies. All good is in His hand, and He has power over everything.",
         "Allah ke siwa koi mabood nahin, woh akela hai, Us ka koi shareek nahin. Usi ki badshahi hai aur Usi ki tareef. Wohi zinda karta hai aur maarta hai, aur woh hamesha zinda hai, kabhi nahin marega. Saari bhalai Usi ke haath mein hai aur woh har cheez par qadir hai.", "", "At-Tirmidhi; Ibn Majah (Hisn al-Muslim 209)"),
    ],
    faqs=[("What is the reward of the market dua?", "At-Tirmidhi reports that Allah writes a million good deeds for the one who says it, wipes away a million sins and raises him a million degrees. Some scholars graded this narration as weak, so read it hoping for Allah's reward."),
          ("Does it apply to shopping malls and online shopping?", "It applies to any market or shopping centre you walk into. For online shopping there is no specific dua, but remembering Allah is always good."),
          ("Should I say it aloud?", "Say it in a low voice as you enter; there is no need to say it loudly.")],
)

PAGES_B["bure-khwab-ki-dua"] = dict(
    date=D, cat="heart kids", short="الرُّؤْيَا",
    title="Bure Khwab ki Dua: What to Do After a Bad Dream or Fear at Night",
    desc="Dua for bad dreams and fear at night from the Sunnah: what to do after a nightmare, the dua for fear while sleeping and the dua when you wake at night, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Bure Khwab ki Dua <span class="gold">(Bad Dreams and Fear at Night)</span>', ar_title="أَعُوذُ بِكَلِمَاتِ اللَّه",
    eyebrow="For Children and Adults Who Wake Up Afraid", card="After a bad dream and for fear at night.",
    intro=("Bad dreams scare children and adults alike. The Sunnah gives simple steps: after a bad dream, blow lightly to your left three times, seek Allah's protection from Shaytan and from the dream's evil, turn onto your other side, and do not tell anyone about it. "
           "If you want, get up and pray. For fear and loneliness at night, there is a dua of protection, and another for when you turn over or wake in the night. "
           f"The duas before sleep are on {LD('sleeping-duas', 'sone ki dua')}."),
    items=[
        ("After a bad dream", ("H", 138, 0, 4), "A`ūdhu billāhi minash-shayṭānir-rajīm. (Blow lightly to your left three times, seek protection from the dream's evil, turn to your other side, and tell no one.)",
         "I seek protection with Allah from Shaytan, the rejected one.", "Main mardood shaitan se Allah ki panah mangta hoon. (Teen martaba baayein taraf halka sa phoonkein, khwab ki buraai se panah mangein, karwat badlein aur kisi ko na batayein.)", "3", "Sahih Muslim (Hisn al-Muslim 114-115)"),
        ("For fear or loneliness at night", ("H", 113), "A`ūdhu bikalimātillāhit-tāmmāti min ghaḍabihī wa `iqābih, wa sharri `ibādih, wa min hamazātish-shayāṭīni wa an yaḥḍurūn.",
         "I seek protection in Allah's perfect words from His anger and His punishment, from the evil of His servants, and from the whispers of the devils and their coming near me.", "Main Allah ke kaamil kalimaat ki panah mangta hoon Us ke ghazab aur Us ki saza se, Us ke bandon ki buraai se, aur shaitanon ke waswason aur un ke mere paas aane se.", "", "Abu Dawud; At-Tirmidhi (Hisn al-Muslim 113)"),
        ("When you turn over or wake at night", ("H", 112), "Lā ilāha illallāhul-Wāḥidul-Qahhār, Rabbus-samāwāti wal-arḍi wa mā baynahumal-`Azīzul-Ghaffār.",
         "There is no god but Allah, the One, the Irresistible, Lord of the heavens and the earth and all between them, the Almighty, the Forgiving.", "Allah ke siwa koi mabood nahin, woh akela hai, sab par ghalib hai, aasmanon aur zameen aur jo in ke darmiyan hai sab ka Rab, zabardast, bahut bakhshne wala.", "", "Al-Hakim; An-Nasa'i (Hisn al-Muslim 112)"),
    ],
    faqs=[("What should I do after a bad dream?", "Blow lightly to your left three times, seek refuge in Allah from Shaytan and from the evil of the dream, turn to your other side, and do not tell anyone about it. You may also get up and pray (Sahih Muslim)."),
          ("Can bad dreams harm me?", "The Prophet, peace be upon him, said that if you do these steps, the bad dream will not harm you (Sahih Muslim)."),
          ("What dua helps a child who is scared at night?", "Teach them A'udhu bikalimatillahit-tammati min ghadabihi..., read Ayatul Kursi and the 3 Quls with them before sleep, and sit with them until they settle.")],
)

PAGES_B["waswasa-ki-dua"] = dict(
    date=D, cat="heart", short="الوَسْوَسَة",
    title="Waswasa ki Dua: Duas Against Whispers of Shaytan in Faith and Namaz",
    desc="Waswasa se bachne ki dua: what to say when doubts about faith come, when Shaytan distracts you in namaz, and the Quranic dua against the whispers of devils, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Waswasa ki Dua <span class="gold">(Whispers of Shaytan)</span>', ar_title="هَمَزَات الشَّيَاطِين",
    eyebrow="When Doubts and Distractions Come", card="For doubts in faith and distraction in prayer.",
    intro=("Waswasa are the whispers Shaytan puts into the heart: unwanted doubts about faith, or thoughts that distract you in namaz and recitation. "
           "Having them is not a sin, and disliking them is a sign of faith. The Sunnah teaches us to seek Allah's protection, stop following the thought, and affirm our belief. "
           "Regular adhkar, the azan and reading Quran also keep Shaytan away. "
           "If waswasa becomes overwhelming, speak to a knowledgeable person you trust and, where needed, a doctor."),
    items=[
        ("Doubts about faith", ("H", 134, 1, 3), "Āmantu billāhi wa rusulih.", "I believe in Allah and His messengers. (Seek protection in Allah and stop following the thought.)", "Main Allah aur Us ke rasoolon par imaan laaya. (Allah ki panah mangein aur us khayal ko wahin chhor dein.)", "", "Sahih Muslim (Hisn al-Muslim 134)"),
        ("When doubts come: recite this verse", ("Q", 57, 3), "Huwal-awwalu wal-ākhiru waẓ-ẓāhiru wal-bāṭin, wa huwa bikulli shay'in `alīm.",
         "He is the First and the Last, the Outward and the Inward, and He knows everything.", "Wohi awwal hai aur wohi aakhir, wohi zaahir hai aur wohi baatin, aur woh har cheez ko jaanta hai.", "", "Quran 57:3 (Abu Dawud; Hisn al-Muslim 135)"),
        ("Distraction in namaz and recitation", ("H", 138, 0, 4), "A`ūdhu billāhi minash-shayṭānir-rajīm. (Then blow lightly to your left three times.)",
         "I seek protection with Allah from Shaytan, the rejected one.", "Main mardood shaitan se Allah ki panah mangta hoon. (Phir teen martaba baayein taraf halka sa phoonkein.)", "3", "Sahih Muslim (Hisn al-Muslim 138)"),
        ("Against the whispers of devils", [("Q", 23, 97, 1, None), ("Q", 23, 98)], "Rabbi a`ūdhu bika min hamazātish-shayāṭīn, wa a`ūdhu bika Rabbi an yaḥḍurūn.",
         "My Lord, I seek Your protection from the whispers of the devils, and I seek Your protection, my Lord, from their coming near me.", "Ae mere Rab, main shaitanon ke waswason se Teri panah mangta hoon, aur ae mere Rab, is se bhi Teri panah mangta hoon ke woh mere paas aayein.", "", "Quran 23:97-98"),
    ],
    faqs=[("Is having waswasa a sin?", "No. The companions complained of such thoughts and the Prophet, peace be upon him, called disliking them clear faith (Sahih Muslim). What matters is not acting on them."),
          ("What is the best dua for waswasa?", "Say A'udhu billahi minash-shaytanir-rajim, Amantu billahi wa rusulih, and Rabbi a'udhu bika min hamazatish-shayatin. Keep up the morning and evening adhkar."),
          ("What if waswasa in wudu and namaz is constant?", "Scholars advise not to repeat wudu or prayer because of doubts, to ignore the whisper, and to seek help from a scholar and, if it is OCD-like, a doctor.")],
)

PAGES_B["zalim-se-hifazat-ki-dua"] = dict(
    date=D, cat="heart", short="الظُّلْم",
    title="Zalim se Hifazat ki Dua: Duas Against Oppression and Enemies",
    desc="Dushman aur zalim se hifazat ki dua from the Quran and Sunnah: Hasbunallahu wa ni'mal wakil, Allahummakfinihim bima shi'ta and more, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Zalim se Hifazat ki Dua <span class="gold">(Against Oppression)</span>', ar_title="حَسْبُنَا اللَّه",
    eyebrow="When You Fear Someone's Harm", card="Duas when facing oppression or fearing people.",
    intro=("When someone treats you unjustly or you fear harm from a person or a group, these are the words the Quran and Sunnah teach. "
           "Hasbunallahu wa ni'mal wakil is what Prophet Ibrahim said when he was thrown into the fire, and what the believers said when told a large army was gathering against them. "
           "Allahummakfinihim bima shi'ta is a short dua that leaves the matter completely to Allah. "
           "Alongside these duas, take every practical step to stay safe and seek help from people who can protect you."),
    items=[
        ("Allah is enough for us", ("H", 128), "Ḥasbunallāhu wa ni`mal-wakīl.", "Allah is enough for us, and He is the best One to rely on.", "Hamare liye Allah kaafi hai, aur woh behtareen kaarsaaz hai.", "", "Sahih al-Bukhari (Hisn al-Muslim 128)"),
        ("When you fear people may harm you", ("H", 132), "Allāhummakfinīhim bimā shi't.", "O Allah, protect me from them in whatever way You will.", "Ae Allah, jis tarah Tu chahe mujhe in se kaafi ho ja.", "", "Sahih Muslim (Hisn al-Muslim 132)"),
        ("When facing an enemy", ("H", 126), "Allāhumma innā naj`aluka fī nuḥūrihim, wa na`ūdhu bika min shurūrihim.",
         "O Allah, we place You before them and seek Your protection from their evil.", "Ae Allah, hum Tujhe un ke muqable mein karte hain aur un ki buraaiyon se Teri panah mangte hain.", "", "Abu Dawud (Hisn al-Muslim 126)"),
        ("You are my support", ("H", 127), "Allāhumma Anta `aḍudī wa Anta naṣīrī, bika aḥūlu wa bika aṣūlu wa bika uqātil.",
         "O Allah, You are my support and You are my helper. By You I move, by You I stand firm and by You I struggle.", "Ae Allah, Tu hi mera sahara hai aur Tu hi mera madadgar hai. Teri hi madad se main chalta hoon, Teri hi madad se hamla karta hoon aur Teri hi madad se larta hoon.", "", "Abu Dawud; At-Tirmidhi (Hisn al-Muslim 127)"),
        ("Save me from the wrongdoers (dua of Musa)", ("Q", 28, 21, 5, None), "Rabbi najjinī minal-qawmiẓ-ẓālimīn.", "My Lord, save me from the wrongdoing people.", "Ae mere Rab, mujhe zalim logon se nijat de.", "", "Quran 28:21"),
        ("Do not make us a trial for the oppressors", [("Q", 10, 85, 4, None), ("Q", 10, 86)], "Rabbanā lā taj`alnā fitnatan lil-qawmiẓ-ẓālimīn, wa najjinā biraḥmatika minal-qawmil-kāfirīn.",
         "Our Lord, do not make us a trial for the oppressive people, and save us by Your mercy from the disbelieving people.", "Ae hamare Rab, hamein zalim logon ke liye aazmaish na bana, aur Apni rehmat se hamein kafir logon se nijat de.", "", "Quran 10:85-86"),
    ],
    faqs=[("What is the best dua against an oppressor?", "Hasbunallahu wa ni'mal wakil, and Allahummakfinihim bima shi'ta. The dua of the oppressed person is also answered, as the Prophet, peace be upon him, warned (Sahih al-Bukhari)."),
          ("Can I make dua against someone who wronged me?", "It is allowed to ask Allah for justice against a real oppressor, but it is better to ask Allah to protect you and to guide or stop them, and forgiveness has a great reward."),
          ("Should I only make dua and do nothing else?", "No. Islam teaches tawakkul with action: make dua, and also take practical steps to protect yourself and your family.")],
)

PAGES_B["musibat-ki-dua"] = dict(
    date=D, cat="heart", short="المُصِيبَة",
    title="Musibat ki Dua: Inna Lillahi wa Inna Ilaihi Raji'un and More",
    desc="Dua when a calamity strikes: Inna lillahi wa inna ilaihi raji'un, Allahumma'jurni fi musibati, Qadarullah wa ma sha'a fa'al and the dua on seeing someone in hardship, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Musibat ki Dua <span class="gold">(When Calamity Strikes)</span>', ar_title="إِنَّا لِلَّهِ",
    eyebrow="For Loss, Hardship and Disappointment", card="Words for loss, disappointment and others' hardship.",
    intro=("Loss and hardship come to everyone. The Sunnah teaches words that turn pain into reward: Inna lillahi wa inna ilaihi raji'un, followed by asking Allah for reward and for something better in return. "
           "Umm Salamah said this dua after her husband died, and Allah replaced him with the Prophet himself, peace be upon him. "
           "When something does not go your way, say Qadarullah wa ma sha'a fa'al rather than 'if only'. "
           f"For deep worry and stress, see {LD('duas-for-anxiety', 'duas for anxiety')}."),
    items=[
        ("When a calamity strikes", ("H", 154), "Innā lillāhi wa innā ilayhi rāji`ūn, Allāhumma'jurnī fī muṣībatī wa akhlif lī khayran minhā.",
         "We belong to Allah and to Him we return. O Allah, reward me in my calamity and replace it for me with something better.", "Hum Allah hi ke hain aur Usi ki taraf laut kar jaane wale hain. Ae Allah, mujhe meri museebat mein ajr de aur mujhe is se behtar badla ata farma.", "", "Sahih Muslim (Hisn al-Muslim 154)"),
        ("When something you dislike happens", ("H", 144), "Qadarullāhu wa mā shā'a fa`al.", "Allah has decreed, and He does what He wills.", "Allah ne yahi muqaddar kiya, aur jo Us ne chaha kiya.", "", "Sahih Muslim (Hisn al-Muslim 144)"),
        ("On seeing someone in hardship (say it quietly)", ("H", 194), "Alḥamdu lillāhil-ladhī `āfānī mimmabtalāka bih, wa faḍḍalanī `alā kathīrin mimman khalaqa tafḍīlā.",
         "All praise is for Allah, who has kept me safe from what He has tested you with, and has favoured me over much of His creation.", "Tamam tareef Allah ke liye hai jis ne mujhe us cheez se bachaya jis mein tumhein mubtala kiya, aur mujhe apni bahut si makhlooq par fazilat di.", "", "At-Tirmidhi (Hisn al-Muslim 194)"),
        ("Patience in hardship", ("Q", 2, 156, 5, None), "Innā lillāhi wa innā ilayhi rāji`ūn.", "We belong to Allah and to Him we return.", "Hum Allah hi ke hain aur Usi ki taraf laut kar jaane wale hain.", "", "Quran 2:156"),
    ],
    faqs=[("When do we say Inna lillahi wa inna ilaihi raji'un?", "At any loss or hardship, big or small: a death, an illness, a lost item or bad news. The Quran praises those who say it with patience (2:155-157)."),
          ("Is Qadarullah wa ma sha'a fa'al said for small things?", "Yes. The Prophet, peace be upon him, taught it for anything that does not go your way, instead of saying 'if only I had done this'."),
          ("Should I say the dua on seeing someone in hardship aloud?", "Scholars advise saying it quietly so the person is not hurt, while helping them if you can.")],
)

PAGES_B["kaffara-e-majlis-ki-dua"] = dict(
    date=D, cat="daily", short="كَفَّارَة<br>المَجْلِس",
    title="Kaffara-e-Majlis ki Dua (Dua at the End of a Gathering)",
    desc="Kaffaratul Majlis: Subhanakallahumma wa bihamdika, ash-hadu an la ilaha illa anta, astaghfiruka wa atubu ilaik, said at the end of any sitting, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Kaffara-e-Majlis ki Dua <span class="gold">(End of a Gathering)</span>', ar_title="سُبْحَانَكَ اللَّهُمَّ",
    eyebrow="Before You Stand Up", card="The dua that wipes away the slips of a sitting.",
    intro=("In any gathering, a family dinner, a class, a meeting or a long phone call, we sometimes say things we should not. "
           "The Prophet, peace be upon him, taught a short dua to say before standing up, and said it wipes away what happened in that sitting. "
           "He also used to say Rabbighfir li, wa tub alayya often while sitting with people. "
           "It is a good habit to end every class with, which is why many teachers say it with their students at the end of the lesson."),
    items=[
        ("At the end of a gathering", ("H", 196), "Subḥānaka Allāhumma wa biḥamdik, ash-hadu an lā ilāha illā Ant, astaghfiruka wa atūbu ilayk.",
         "Glory be to You, O Allah, and all praise is Yours. I bear witness that there is no god but You. I ask Your forgiveness and turn to You in repentance.", "Ae Allah, Tu paak hai aur tamam tareef Teri hai. Main gawahi deta hoon ke Tere siwa koi mabood nahin. Main Tujh se maafi mangta hoon aur Teri taraf tauba karta hoon.", "", "At-Tirmidhi; Abu Dawud; An-Nasa'i (Hisn al-Muslim 196)"),
        ("Said often while sitting with people", ("H", 195, 24, 32), "Rabbighfir lī wa tub `alayya, innaka Antat-Tawwābul-Ghafūr.",
         "My Lord, forgive me and accept my repentance. You are the Accepter of repentance, the Forgiving.", "Mere Rab, mujhe maaf farma aur meri tauba qabool farma, beshak Tu tauba qabool karne wala, bakhshne wala hai.", "", "At-Tirmidhi; Abu Dawud (Hisn al-Muslim 195)"),
    ],
    faqs=[("What does Kaffara-e-Majlis mean?", "Kaffarah means expiation and majlis means a sitting or gathering. It is the dua that wipes away the minor slips of speech in that sitting."),
          ("When exactly should it be said?", "Just before you stand up to leave the gathering. It can also be said at the end of a class, meeting or long conversation."),
          ("Can it be said after a good gathering too?", "Yes. If the gathering was good, it seals it with goodness; if there were mistakes, it wipes them away, as the hadith explains.")],
)

PAGES_B["chheenk-ki-dua"] = dict(
    date=D, cat="daily kids", short="العُطَاس",
    title="Chheenk ki Dua: What to Say When You Sneeze (Alhamdulillah, Yarhamukallah)",
    desc="Sneezing dua in Islam: say Alhamdulillah, the listener replies Yarhamukallah, and you answer Yahdikumullahu wa yuslihu balakum, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Chheenk ki Dua <span class="gold">(Sneezing Dua)</span>', ar_title="الحَمْدُ لِلَّه",
    eyebrow="Three Short Lines of Good Manners", card="What the sneezer and the listener say.",
    intro=("Sneezing comes with its own small conversation in Islam. The one who sneezes says Alhamdulillah; the one who hears replies Yarhamukallah; and the sneezer answers with a dua for guidance. "
           "It is one of the rights Muslims have over each other, and children love learning it because they get to use it with their family every day. "
           "If a non-Muslim sneezes and praises Allah, the reply is slightly different, as shown below."),
    items=[
        ("The one who sneezes says", ("H", 188, 4, 5), "Alḥamdu lillāh.", "All praise is for Allah.", "Tamam tareef Allah ke liye hai.", "", "Sahih al-Bukhari (Hisn al-Muslim 188)"),
        ("The one who hears replies", ("H", 188, 11, 12), "Yarḥamukallāh.", "May Allah have mercy on you.", "Allah tum par reham kare.", "", "Sahih al-Bukhari (Hisn al-Muslim 188)"),
        ("The sneezer answers", ("H", 188, 19, 22), "Yahdīkumullāhu wa yuṣliḥu bālakum.", "May Allah guide you and set your affairs right.", "Allah tumhein hidayat de aur tumhare haal ko durust kare.", "", "Sahih al-Bukhari (Hisn al-Muslim 188)"),
        ("If a non-Muslim sneezes and praises Allah", ("H", 189), "Yahdīkumullāhu wa yuṣliḥu bālakum.", "May Allah guide you and set your affairs right.", "Allah tumhein hidayat de aur tumhare haal ko durust kare.", "", "At-Tirmidhi (Hisn al-Muslim 189)"),
    ],
    faqs=[("What do you say when someone sneezes?", "If they say Alhamdulillah, reply Yarhamukallah (to a woman: Yarhamukillah). They then say Yahdikumullahu wa yuslihu balakum."),
          ("What if the person does not say Alhamdulillah?", "The Prophet, peace be upon him, did not reply to a man who sneezed without praising Allah, so the reply is for those who say Alhamdulillah."),
          ("Is there anything to do if someone sneezes many times?", "The reply is given up to three times. After that, the Prophet, peace be upon him, said the person has a cold.")],
)

PAGES_B["tasbih-fatima"] = dict(
    date=D, cat="daily", short="التَّسْبِيح",
    title="Tasbih Fatima: SubhanAllah 33, Alhamdulillah 33, Allahu Akbar 34",
    desc="Tasbih-e-Fatima and the virtues of tasbih from authentic hadith: when to read it, how many times, and the best words of dhikr, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Tasbih Fatima <span class="gold">and the Virtue of Tasbih</span>', ar_title="سُبْحَانَ اللَّه",
    eyebrow="The Gift to Fatimah", card="SubhanAllah 33, Alhamdulillah 33, Allahu Akbar 34, and more.",
    intro=("When Fatimah, may Allah be pleased with her, asked her father for a servant to help with the hard work of the home, the Prophet, peace be upon him, taught her and Ali something he said was better: "
           "SubhanAllah 33 times, Alhamdulillah 33 times and Allahu Akbar 34 times before sleeping. This is known as Tasbih Fatima. "
           "The same words are read after every prayer, and the hadith below describe the great reward of these light words. "
           "The Prophet counted his tasbih on the fingers of his right hand."),
    items=[
        ("Tasbih Fatima (before sleeping)", ("H", 106), "Subḥānallāh (33 times), al-ḥamdu lillāh (33 times), Allāhu akbar (34 times).",
         "Glory be to Allah (33), all praise is for Allah (33), Allah is the Greatest (34).", "Allah paak hai (33), tamam tareef Allah ke liye hai (33), Allah sab se bara hai (34).", "100", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 106)"),
        ("Light on the tongue, heavy on the scale", ("H", 256, 15, 20), "Subḥānallāhi wa biḥamdih, subḥānallāhil-`aẓīm.",
         "Glory be to Allah and praise Him; glory be to Allah the Most Great. Two phrases light on the tongue, heavy on the scale and loved by the Most Merciful.", "Allah paak hai apni tareef ke saath, Allah paak hai jo azmat wala hai. Do kalimaat jo zubaan par halke, mizaan mein bhaari aur Rahman ko mehboob hain.", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 256)"),
        ("100 times a day: sins wiped away", ("H", 254, 7, 9), "Subḥānallāhi wa biḥamdih.", "Glory be to Allah and praise Him. Whoever says it 100 times a day has his sins wiped away, even if they are like the foam of the sea.", "Allah paak hai apni tareef ke saath. Jo din mein 100 martaba kahe us ke gunah mita diye jaate hain chahe samandar ki jhaag ke barabar hon.", "100", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 254)"),
        ("Dearer than everything the sun rises on", ("H", 257, 7, 16), "Subḥānallāh, wal-ḥamdu lillāh, wa lā ilāha illallāh, wallāhu akbar.",
         "Glory be to Allah, all praise is for Allah, there is no god but Allah, and Allah is the Greatest.", "Allah paak hai, tamam tareef Allah ke liye hai, Allah ke siwa koi mabood nahin, aur Allah sab se bara hai.", "", "Sahih Muslim (Hisn al-Muslim 257)"),
        ("A palm tree in Jannah", ("H", 259, 2, 5), "Subḥānallāhil-`aẓīmi wa biḥamdih.", "Glory be to Allah the Most Great, and praise Him. A palm tree is planted in Paradise for whoever says it.", "Allah azmat wala paak hai apni tareef ke saath. Jo yeh kahe us ke liye jannat mein khajoor ka darakht laga diya jaata hai.", "", "At-Tirmidhi (Hisn al-Muslim 259)"),
        ("A treasure of Jannah", ("H", 260, 24, 29), "Lā ḥawla wa lā quwwata illā billāh.", "There is no power and no strength except with Allah. The Prophet called it a treasure from the treasures of Paradise.", "Allah ke siwa na koi taaqat hai na quwwat. Nabi (ﷺ) ne ise jannat ke khazanon mein se ek khazana farmaya.", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 260)"),
    ],
    faqs=[("How do you read Tasbih Fatima?", "SubhanAllah 33 times, Alhamdulillah 33 times and Allahu Akbar 34 times, making 100. Read it before sleeping, and the same words are read after every fard prayer."),
          ("Is it better to count on fingers or a tasbih?", "The Prophet, peace be upon him, counted on the fingers of his right hand (Abu Dawud, At-Tirmidhi). Many scholars also allow a tasbih bead string; fingers follow the Sunnah most closely."),
          ("Why is it called Tasbih Fatima?", "Because the Prophet, peace be upon him, taught it to his daughter Fatimah and her husband Ali when she asked for a servant (Sahih al-Bukhari, Sahih Muslim).")],
)

PAGES_B["shukr-ki-dua"] = dict(
    date=D, cat="daily", short="الشُّكْر",
    title="Shukr ki Dua: Duas of Thanks and Sajda-e-Shukr in Islam",
    desc="Shukr ki dua for good news and bad: Alhamdulillahil-ladhi bi ni'matihi tatimmus-salihat, Alhamdulillahi ala kulli hal, and Sajda-e-Shukr, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Shukr ki Dua <span class="gold">(Duas of Thanks)</span>', ar_title="الحَمْدُ لِلَّه",
    eyebrow="For Good News and Every State", card="Thanks for good news, every state, and Sajda-e-Shukr.",
    intro=("Gratitude is at the heart of a believer's life. When good news reached the Prophet, peace be upon him, he thanked Allah with special words, and when something unpleasant happened he praised Allah in every state. "
           "He also fell into a sajda of thanks, Sajda-e-Shukr, when something pleased him. "
           "Results day, a new job, a healthy baby, recovery from illness: these are the moments for these words. "
           "Thanking Allah is also a reason for more blessings, as Allah says: if you are grateful, I will surely increase you (14:7)."),
    items=[
        ("When good news comes", ("H", 218, 11, 16), "Alḥamdu lillāhil-ladhī bini`matihī tatimmuṣ-ṣāliḥāt.", "All praise is for Allah, by whose blessing good things are completed.", "Tamam tareef Allah ke liye hai jis ki ne'mat se sab achhe kaam poore hote hain.", "", "Ibn as-Sunni; Al-Hakim (Hisn al-Muslim 218)"),
        ("When something unpleasant happens", ("H", 218, 22, 26), "Alḥamdu lillāhi `alā kulli ḥāl.", "All praise is for Allah in every state.", "Har haal mein tamam tareef Allah ke liye hai.", "", "Ibn as-Sunni; Al-Hakim (Hisn al-Muslim 218)"),
        ("Sajda-e-Shukr (prostration of thanks)", ("H", 41, 0, 2), "Subḥāna Rabbiyal-A`lā. (Fall into one sajda of thanks when good news reaches you, praise Allah and thank Him in your own words.)",
         "Glory be to my Lord, the Most High. When something pleased the Prophet, he fell into prostration in thanks to Allah.", "Paak hai mera Rab jo sab se buland hai. Jab Nabi (ﷺ) ko koi khushi ki khabar milti to Allah ka shukr ada karne ke liye sajde mein gir jaate.", "", "Abu Dawud; At-Tirmidhi; Ibn Majah (Hisn al-Muslim 242)"),
        ("When surprised or amazed", ("H", 240), "Subḥānallāh! (or: Allāhu akbar!)", "Glory be to Allah! (or: Allah is the Greatest!)", "Allah paak hai! (ya: Allah sab se bara hai!)", "", "Sahih al-Bukhari; Sahih Muslim (Hisn al-Muslim 240-241)"),
    ],
    faqs=[("What is the dua for good news?", "Alhamdulillahil-ladhi bi ni'matihi tatimmus-salihat. Many people also make Sajda-e-Shukr, a single prostration of thanks."),
          ("How is Sajda-e-Shukr done?", "Make one sajda when good news reaches you, say Subhana Rabbiyal A'la and thank Allah in your own words, then sit up. Many scholars say wudu and facing the qiblah are recommended but not a condition."),
          ("What should I say when something bad happens?", "Alhamdulillahi ala kulli hal, and Inna lillahi wa inna ilaihi raji'un for a loss. See our page on musibat ki dua.")],
)

PAGES_B["jazakallah-khair"] = dict(
    date=D, cat="daily kids", short="جَزَاكَ اللَّهُ",
    title="Jazakallah Khair Meaning and Reply, and Other Duas for People",
    desc="Jazakallah khair meaning and how to reply, plus the Sunnah replies to 'May Allah bless you', 'I love you for Allah's sake' and praise, with Arabic, transliteration and meaning in English and Roman Urdu.",
    h1='Jazakallah Khair <span class="gold">and Duas for People</span>', ar_title="جَزَاكَ اللَّهُ خَيْرًا",
    eyebrow="Islamic Manners in Everyday Words", card="Thanking people and replying with a dua.",
    intro=("In the Sunnah, thanking people is done with a dua. Instead of just saying thank you, the Prophet, peace be upon him, taught Jazakallahu khayran, may Allah reward you with good, and said it is the most complete way to praise someone who did you a favour. "
           "This page collects the short Sunnah replies for everyday moments: when someone does you good, says May Allah bless you, tells you they love you for Allah's sake, or praises you. "
           "They are perfect for teaching children polite Islamic manners."),
    items=[
        ("When someone does you a favour", ("H", 198), "Jazākallāhu khayrā.", "May Allah reward you with good. (To a woman: Jazākillāhu khayrā; to a group: Jazākumullāhu khayrā.)", "Allah aap ko behtareen badla de. (Aurat ke liye: Jazakillahu khaira; kai logon ke liye: Jazakumullahu khaira.)", "", "At-Tirmidhi (Hisn al-Muslim 198)"),
        ("Reply to 'May Allah bless you'", ("H", 204), "Wa fīka bārakallāh.", "And may Allah bless you too.", "Aur Allah aap mein bhi barkat de.", "", "Ibn as-Sunni (Hisn al-Muslim 204)"),
        ("Reply to 'May Allah forgive you'", ("H", 197), "Wa lak.", "And you too.", "Aur aap ko bhi.", "", "Ahmad (Hisn al-Muslim 197)"),
        ("Reply to 'I love you for Allah's sake'", ("H", 200), "Aḥabbakal-ladhī aḥbabtanī lah.", "May the One for whose sake you love me love you.", "Woh zaat tum se mohabbat kare jis ki khaatir tum ne mujh se mohabbat ki.", "", "Abu Dawud (Hisn al-Muslim 200)"),
        ("When someone praises you", ("H", 232), "Allāhumma lā tu'ākhidhnī bimā yaqūlūn, waghfir lī mā lā ya`lamūn, (waj`alnī khayran mimmā yaẓunnūn).",
         "O Allah, do not take me to account for what they say, forgive me for what they do not know, (and make me better than they think).", "Ae Allah, jo yeh keh rahe hain us par meri pakar na farma, jo yeh nahin jaante woh mujhe maaf kar de, (aur mujhe us se behtar bana de jo yeh gumaan karte hain).", "", "Al-Bukhari in Al-Adab al-Mufrad (Hisn al-Muslim 232)"),
    ],
    faqs=[("What does Jazakallah khair mean?", "It means 'May Allah reward you with good'. The Prophet, peace be upon him, said whoever is done a favour and says it has praised the person in the best way (At-Tirmidhi)."),
          ("How do you reply to Jazakallah khair?", "A common reply is Wa iyyakum or Wa antum fa jazakumullahu khayran, meaning 'and you too'. Saying Barakallahu fik is also good."),
          ("Is it Jazakallah or JazakAllah khair?", "Both are spellings of the same Arabic words. Jazakallahu khayran is the full form; for a woman say Jazakillahu khayran and for a group Jazakumullahu khayran.")],
)

ORDER_B = list(PAGES_B)
