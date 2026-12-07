"""Deep, page-specific teaching content for service pages (part A).
Each slug maps to a list of blocks. A block can have a table (head, rows) and/or cards [(h3, p)].
Arabic Quran words come from data/quran-uthmani.json via Q(surah, ayah, w0, w1), never typed by hand."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from quran_text import fix

_QD = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "quran-uthmani.json"), encoding="utf-8"))


def Q(s, a, w0, w1=None):
    words = _QD[s - 1]["verses"][a - 1]["text"].split()
    w1 = w0 + 1 if w1 is None else w1
    return f'<span class="kbd-ar" lang="ar" dir="rtl">{fix(" ".join(words[w0:w1]))}</span>'


def AR(t):
    return f'<span class="kbd-ar" lang="ar" dir="rtl">{t}</span>'


C = {}

C["noorani-qaida-online"] = [
    dict(
        eyebrow="Letters That Sound Alike",
        h2="Noorani Qaida Letters Children Mix Up, and How to Tell Them Apart",
        intro="Most mistakes in the Qaida stage come from a few pairs of letters that sound close to English ears. These are the pairs our teachers spend the most time on, and the simple way each one is explained to a child.",
        table=(["Letters", "Where the sound comes from", "How the teacher explains it"], [
            [AR("ث &nbsp; س"), "Tha: tip of the tongue between the teeth. Seen: tip of the tongue behind the lower teeth, with a whistle.", "Tha is the soft sound in \"think\". Seen is a snake hiss. Tongue out for tha, tongue in for seen."],
            [AR("ح &nbsp; ه"), "Haa: middle of the throat, tight and breathy. Ha: the deepest part of the throat, a soft breath.", "Haa is the sound you make when you breathe on cold glass, but tighter. Ha is just a sigh."],
            [AR("ع &nbsp; ء"), "Ayn: middle of the throat, voiced. Hamza: deepest part of the throat, a quick stop.", "Hamza is the little catch in \"uh-oh\". Ayn is a squeezed, longer sound from lower down. Children practise with عَ then أَ, one after the other."],
            [AR("ص &nbsp; س"), "Both whistle, but saad lifts the back of the tongue and is heavy.", "Saad is seen with a full, round mouth. Say س then ص and feel the tongue rise."],
            [AR("ط &nbsp; ت"), "Both use the tip of the tongue on the gum line, but taa is heavy and stronger.", "Taa is a big, deep \"t\". Ta is the light English \"t\"."],
            [AR("ظ &nbsp; ذ &nbsp; ز"), "Dhaa and dhaal: tongue tip between the teeth (dhaa heavy, dhaal light). Zay: tongue behind the teeth, with a buzz.", "Dhaal is the \"th\" in \"this\". Dhaa is the same, heavy. Zay is a bee buzzing."],
            [AR("ض &nbsp; د"), "Daad: the side of the tongue against the upper molars, heavy. Daal: tip of the tongue, light.", "Daad is the hardest letter in Arabic, so we keep coming back to it, a little each lesson, rather than forcing it on day one."],
            [AR("ق &nbsp; ك"), "Qaaf: the very back of the tongue against the soft palate, deep. Kaaf: a little further forward, light.", "Qaaf comes from where you swallow and sounds deep. Kaaf is the English \"k\"."],
            [AR("خ &nbsp; غ"), "Both from the top of the throat. Khaa is breathy, ghayn is voiced.", "Khaa is clearing the throat. Ghayn is like gargling water."],
        ]),
    ),
    dict(
        eyebrow="Common Reading Mistakes",
        h2="6 Mistakes Beginners Make in the Qaida, and How We Fix Them",
        intro="These habits are easy to fix in the first months and hard to fix years later, which is why the teacher corrects them gently every time they appear.",
        cards=[
            ("Stretching short vowels", "Reading بَ as \"baa\" turns a short fatha into a long madd. The teacher claps once for a short vowel and twice for a long one, so the child feels the difference."),
            ("Adding a vowel on sukoon", "A letter with sukoon has no vowel, so أَبْ is \"ab\", not \"aba\". Children practise joining the sukoon letter to the letter before it in one breath."),
            ("Not holding the shaddah", "A shaddah doubles the letter. رَبَّ is \"rab-ba\", with a small hold on the ب. The teacher reads it slowly first, then at normal speed."),
            ("Reading letter names, not sounds", "Children who learned \"alif, baa, taa\" sometimes read the names instead of the sounds. From the harakat lessons on, the teacher asks for sounds only."),
            ("Mixing heavy and light letters", "Heavy letters such as ص ض ط ظ ق خ غ fill the mouth. Light letters do not. Mixing them changes the word, so pairs are practised side by side."),
            ("Rushing to finish the page", "Speed comes last. A slow, correct line is better than a fast page with mistakes, so the teacher ends the lesson where the child is still reading well."),
        ],
        grid="",
    ),
]

C["online-tajweed-classes"] = [
    dict(
        eyebrow="Start Where It Matters Most",
        h2="Al-Fatiha Tajweed Checklist: What the Teacher Listens For",
        intro="Al-Fatiha is recited in every rakat, so Tajweed classes usually start here. These are the points a teacher checks word by word. The Arabic is taken from the standard Uthmani text.",
        table=(["Word", "Ayah", "What to get right"], [
            [Q(1, 1, 0, 2), "1:1", "The lam of Allah is light here, because the letter before it has a kasra."],
            [Q(1, 1, 2), "1:1", "The lam is silent and the ra is doubled (lam shamsiyyah). Haa comes from the middle of the throat, not a soft \"h\". The small standing alif is stretched 2 counts."],
            [Q(1, 2, 0), "1:2", "Haa again, not ha. The meem with sukoon before the daal is read clearly, with no ghunnah (izhar shafawi)."],
            [Q(1, 2, 1), "1:2", "The lam of Allah is light again, after a kasra."],
            [Q(1, 2, 2), "1:2", "The ra with fatha is heavy. The baa with shaddah is held."],
            [Q(1, 2, 3), "1:2", "Ayn from the middle of the throat, not a hamza. When stopping, the yaa can be stretched 2, 4 or 6 counts (madd 'arid lis-sukoon)."],
            [Q(1, 5, 0), "1:5", "Hold the shaddah on the yaa. Reading it without the shaddah is a clear mistake that changes the word."],
            [Q(1, 5, 3), "1:5", "Seen is light. Do not let it become a heavy saad."],
            [Q(1, 6, 1), "1:6", "Saad is heavy and the ra is heavy. Do not soften it into a seen."],
            [Q(1, 6, 2), "1:6", "Qaaf from the back of the tongue, not a kaaf. The taa is light, not a heavy taa."],
            [Q(1, 7, 2), "1:7", "The noon with sukoon before ayn is read clearly (izhar). The ending is \"-ta\", not \"-tu\": changing it changes who did the favour."],
            [Q(1, 7, 5), "1:7", "Ghayn from the top of the throat, and the daad read as daad, not as a daal or a zay."],
            [Q(1, 7, 8), "1:7", "Daad, not dhaa: the two letters give different words. The madd before the doubled lam is a compulsory madd lazim, stretched 6 counts."],
        ]),
    ),
    dict(
        eyebrow="Clear and Hidden Mistakes",
        h2="Lahn Jali and Lahn Khafi: Which Tajweed Mistakes Matter Most",
        intro="Scholars of Tajweed divide mistakes into two kinds. Knowing the difference helps students see why the teacher fixes some things first.",
        cards=[
            ("Lahn jali (clear mistakes)", "Changing a letter, a vowel or adding or dropping a letter, such as reading ح as ه or a fatha as a damma. These can change the meaning, so every reader must avoid them. They are corrected first."),
            ("Lahn khafi (hidden mistakes)", "Missing the full length of a madd, a weak ghunnah or a light letter read heavy. The meaning stays, but the recitation is not complete. These are polished once clear mistakes are gone."),
            ("Why Al-Fatiha comes first", "Al-Fatiha is a pillar of every prayer, and most adults have recited it for years with the same habits. Fixing it first improves every salah from the first weeks."),
            ("How corrections work online", "The teacher listens to one ayah at a time, names the rule in simple words, recites it correctly and asks the student to repeat until it is right, then moves on."),
        ],
        grid="two",
    ),
]

C["learn-quran-online-for-beginners"] = [
    dict(
        eyebrow="A 2-Minute Self-Check",
        h2="Where Should You Start? Find Your Level Before Your First Class",
        intro="Read the lines below and pick the one that sounds most like you. Your teacher will confirm your level in the free trial, but this gives you an idea of where you will begin.",
        table=(["If you...", "You will probably start with"], [
            ["cannot recognise the Arabic letters yet", "<a href=\"../noorani-qaida-online/\" class=\"in-link\">Noorani Qaida</a> from the first lesson"],
            ["know the letters but struggle when they join together", "The joining and harakat lessons of the Qaida, then Quran reading"],
            ["can read slowly, letter by letter, with some mistakes", "Quran reading (Nazra) from the short surahs of Juz Amma, with every mistake corrected"],
            ["read fairly well but learned long ago and never checked your pronunciation", "Nazra with a focus on correcting old habits, starting with Al-Fatiha"],
            ["read fluently and want to recite beautifully", "<a href=\"../online-tajweed-classes/\" class=\"in-link\">Tajweed classes</a>"],
            ["read fluently and want to memorise", "<a href=\"../juz-amma-memorization-online/\" class=\"in-link\">Juz Amma memorisation</a> or the <a href=\"../online-hifz-program/\" class=\"in-link\">Hifz program</a>"],
        ]),
    ),
    dict(
        eyebrow="Choosing a Mushaf",
        h2="Indo-Pak or Madani Mushaf? The Differences Beginners Notice",
        intro="Both scripts contain exactly the same Quran. They only differ in how the letters and signs are written, so pick the one your family uses and stay with it while you learn. Our teachers teach from either.",
        table=(["", "Indo-Pak script", "Madani (Uthmani) script"], [
            ["Where it is common", "Pakistan, India, Bangladesh and families from South Asia in the UK, USA and Canada", "Saudi Arabia, the Gulf and most Arab countries, and many converts"],
            ["Letter style", "Thicker letters with more space, which many beginners find easier to read", "Finer Naskh-style letters, closer to printed Arabic books"],
            ["Silent letters", "Left without any vowel sign", "Marked with a small circle above the letter"],
            ["Stop signs", "Many stop signs, including ط ج ز ص ق and م", "Fewer stop signs: mainly م، لا، ج، صلى، قلى and the three-dot pair"],
            ["Page layout", "Editions with 13, 15 or 16 lines a page", "Usually 604 pages of 15 lines, each page ending at the end of an ayah"],
        ]),
    ),
]

C["online-quran-classes-for-kids"] = [
    dict(
        eyebrow="Inside a Lesson",
        h2="What Happens in a 30-Minute Quran Class for Kids",
        intro="A typical lesson for a child in the Qaida or early reading stage. The teacher adjusts it to your child's age and mood that day, and shortens activities when a young child gets tired.",
        table=(["Minutes", "What happens", "Why"], [
            ["0–3", "Salam, a short dua such as Rabbi zidni ilma, and a quick chat", "Children learn better when they feel relaxed and welcome"],
            ["3–8", "Your child reads yesterday's lesson alone first", "Revision before new work is what makes letters stick"],
            ["8–20", "New lesson: the teacher reads, your child repeats, mistakes are corrected at once", "Short repetition is how children copy the correct sound"],
            ["20–25", "A quick game: find the letter, a faster round or a little quiz", "A change of activity keeps young children focused"],
            ["25–30", "One dua or one short hadith, the practice task for tomorrow and a word for parents", "Learning links to daily life, and parents know what to practise"],
        ]),
    ),
    dict(
        eyebrow="For Parents",
        h2="How to Help Your Child Between Quran Classes",
        intro="The teacher does the teaching. What helps most at home is a small, steady routine and a lot of encouragement.",
        cards=[
            ("Same time every day", "Ten minutes after Maghrib or before school, at the same time each day, works better than a long session once a week."),
            ("Ten minutes is enough", "Ask your child to read the day's practice line three times. Stop while they still want to read more."),
            ("Listen, do not test", "Sit with them and listen. If you hear a mistake, let the teacher fix it in class rather than turning practice into a test."),
            ("Praise the effort", "Say what they did well: \"You held the shaddah perfectly.\" Specific praise makes children want to read again tomorrow."),
            ("One place for everything", "Keep the Qaida or mushaf, headphones and the device in one spot, so class starts on time without a search."),
            ("Let them teach you", "Ask your child to teach you the letter they learned today. Explaining it is one of the best ways to remember it."),
        ],
        grid="",
    ),
]

C["online-quran-classes-for-women"] = [
    dict(
        eyebrow="Plans That Fit Your Life",
        h2="Quran Study Plans for Every Season of a Woman's Life",
        intro="There is no single right way to study. These are the plans sisters most often choose, depending on what their days look like right now. You can change your plan whenever life changes.",
        cards=[
            ("Working women", "Two classes a week, early morning or after work, with ten minutes of reading on the other days. Weekends work well for longer Tajweed or Tafseer classes."),
            ("Mothers of young children", "Classes during nap time or school hours, with the camera off. Many mothers book their class straight after their child's, so one routine covers both."),
            ("Pregnancy and after birth", "Shorter, flexible lessons and easy rescheduling. Listening and meaning-based classes are a gentle way to keep going on tiring days."),
            ("University students", "Four short classes a week fit between lectures. Exam weeks can switch to revision only, so progress is not lost."),
            ("Older sisters", "A patient, slow pace with larger text on screen. Many grandmothers start with the Qaida and read their first page of the Quran within months."),
            ("Revert sisters", "Al-Fatiha, salah and the meaning of short surahs first, then reading. See our <a href=\"../quran-classes-for-new-muslims/\" class=\"in-link\">classes for new Muslims</a>."),
        ],
        grid="",
    ),
    dict(
        eyebrow="Keep Learning Every Day",
        h2="What You Can Study on Days You Are Not Reciting",
        intro="Scholars differ on reciting the Quran during menstruation and after childbirth, and most say the mushaf should not be touched directly. Follow the view of the scholar you trust. Many sisters keep their class and switch the lesson to one of these.",
        cards=[
            ("Tajweed theory", "Learn the rules, the makharij and the signs in the mushaf, ready to apply when recitation resumes."),
            ("Meaning and Tafseer", "Study the meaning of the surahs you already recite, so your salah feels new when you return to it."),
            ("Listening practice", "Listen to the next lesson recited by your teacher or a well-known reciter, which makes memorising and reading easier later."),
            ("Duas and dhikr", "Learn the <a href=\"../duas-azkar/morning-evening-azkar/\" class=\"in-link\">morning and evening adhkar</a> and daily duas with meaning."),
        ],
        grid="four",
    ),
]

C["female-quran-teachers"] = [
    dict(
        eyebrow="What a Teacher Listens For",
        h2="What Your Female Quran Teacher Checks Every Time You Recite",
        intro="A good teacher hears far more than whether a word is right or wrong. These are the six things she listens for in each line, from the first Qaida lesson to Hifz.",
        table=(["Area", "What she checks", "A typical mistake"], [
            ["Makharij", "Each letter comes from its correct point in the mouth or throat", "Reading ح like ه, or ع like a hamza"],
            ["Heavy and light letters", "Heavy letters fill the mouth, light letters do not", "Reading ص like س, or ط like ت"],
            ["Harakat", "Every vowel is the right one and the right length", "A fatha read like a damma, or a short vowel stretched"],
            ["Madd", "Long vowels are stretched the correct number of counts", "Cutting a 6-count madd short in Al-Fatiha"],
            ["Ghunnah", "The nasal sound is held on noon and meem where the rules require it", "Skipping the ghunnah on a doubled noon or meem"],
            ["Stopping and starting", "You stop at a sensible place and start again correctly", "Stopping in the middle of a phrase and changing the meaning"],
        ]),
    ),
    dict(
        eyebrow="Staying in Touch",
        h2="An Example of a Teacher's Update to Parents",
        intro="Parents are kept up to date on WhatsApp. This is an example of the kind of short note a teacher might send after a child's lesson.",
        cards=[
            ("Today", "Qaida lesson on tanween. Read the first half of the page with only two mistakes."),
            ("Going well", "The letters ح and ه are now clear every time, masha Allah."),
            ("Practise this week", "Read the last four lines three times a day. Listen for the \"n\" sound at the end of each word."),
            ("Next class", "Second half of the tanween page, then a quick revision of sukoon."),
        ],
        grid="four",
    ),
]

C["free-trial"] = [
    dict(
        eyebrow="Get Ready",
        h2="How to Prepare for Your 2 Free Quran Classes",
        intro="A few minutes of preparation means the free classes are spent learning, not fixing sound or looking for the book.",
        cards=[
            ("A laptop or tablet", "A phone works, but a bigger screen makes the shared Qaida or mushaf page much easier to read."),
            ("Headphones", "The teacher needs to hear every letter clearly. Headphones with a microphone help more than anything else."),
            ("A quiet corner", "Away from the television and siblings. For young children, a parent sitting nearby helps a lot."),
            ("The book, if you have it", "Your Qaida or mushaf, or our <a href=\"../downloads/noorani-qaida-quran-online-tarteel.pdf\" class=\"in-link\">free Noorani Qaida PDF</a>. If you have nothing, the teacher shares the page on screen."),
        ],
        grid="four",
    ),
    dict(
        eyebrow="Level Check",
        h2="What the Teacher Checks in Your First Free Class",
        intro="The first class is partly a gentle level check, so the plan fits the student from day one. There is no test to pass and nothing to prepare beyond what you already know.",
        table=(["If the student...", "The teacher usually suggests"], [
            ["does not know the Arabic letters yet", "Noorani Qaida from the first lesson"],
            ["knows the letters but cannot join them", "The joining and harakat lessons of the Qaida"],
            ["reads slowly with mistakes", "Quran reading (Nazra) with every mistake corrected"],
            ["reads fluently", "Tajweed, Juz Amma memorisation or Hifz"],
            ["wants to understand what she recites", "Translation and Tafseer"],
            ["is new to Islam", "Al-Fatiha, wudu and salah first, then reading"],
        ]),
    ),
]
