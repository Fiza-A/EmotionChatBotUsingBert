SUPPORTED_LANGUAGES = [
    "English",
    "Hindi",
    "Kannada",
    "Tamil",
    "Telugu",
    "Malayalam",
    "Marathi",
    "Bengali",
    "Punjabi",
    "Spanish",
    "Korean",
    "Japanese",
]


LANGUAGE_ALIASES = {
    "english": "English",
    "hindi": "Hindi",
    "bollywood": "Hindi",
    "kannada": "Kannada",
    "sandalwood": "Kannada",
    "tamil": "Tamil",
    "kollywood": "Tamil",
    "telugu": "Telugu",
    "tollywood": "Telugu",
    "malayalam": "Malayalam",
    "marathi": "Marathi",
    "bengali": "Bengali",
    "bangla": "Bengali",
    "punjabi": "Punjabi",
    "spanish": "Spanish",
    "korean": "Korean",
    "kpop": "Korean",
    "japanese": "Japanese",
    "jpop": "Japanese",
}


SCRIPT_RANGES = {
    "Hindi": [(0x0900, 0x097F)],
    "Bengali": [(0x0980, 0x09FF)],
    "Punjabi": [(0x0A00, 0x0A7F)],
    "Tamil": [(0x0B80, 0x0BFF)],
    "Telugu": [(0x0C00, 0x0C7F)],
    "Kannada": [(0x0C80, 0x0CFF)],
    "Malayalam": [(0x0D00, 0x0D7F)],
    "Korean": [(0xAC00, 0xD7AF), (0x1100, 0x11FF)],
    "Japanese": [(0x3040, 0x30FF), (0x4E00, 0x9FFF)],
}


ROMANIZED_LANGUAGE_HINTS = {
    "Hindi": [
        "hai",
        "hoon",
        "nahi",
        "mujhe",
        "tum",
        "pyaar",
        "dil",
        "gaane",
        "gana",
    ],
    "Kannada": [
        "nanu",
        "illa",
        "beku",
        "kannada",
        "haadu",
        "preethi",
        "yen",
        "yake",
    ],
    "Tamil": [
        "naan",
        "illa",
        "venum",
        "paatu",
        "kadhal",
        "enna",
        "romba",
        "tamil",
    ],
    "Telugu": [
        "nenu",
        "ledu",
        "kavali",
        "paata",
        "prema",
        "telugu",
        "chala",
        "enti",
    ],
    "Malayalam": [
        "njan",
        "illa",
        "venam",
        "paattu",
        "sneham",
        "malayalam",
        "entha",
    ],
    "Punjabi": [
        "main",
        "nahi",
        "punjabi",
        "gaane",
        "pyaar",
        "dil",
        "yaar",
    ],
    "Bengali": [
        "ami",
        "bhalo",
        "na",
        "gaan",
        "bengali",
        "bangla",
        "tomake",
    ],
    "Spanish": [
        "hola",
        "quiero",
        "canciones",
        "amor",
        "triste",
        "feliz",
        "espanol",
        "español",
    ],
}


EMOTION_TO_MOOD = {
    "admiration": "positive",
    "amusement": "energetic",
    "anger": "intense",
    "annoyance": "intense",
    "approval": "positive",
    "caring": "calm",
    "confusion": "calm",
    "curiosity": "positive",
    "desire": "romantic",
    "disappointment": "sad",
    "disapproval": "intense",
    "disgust": "intense",
    "embarrassment": "sad",
    "excitement": "energetic",
    "fear": "calm",
    "gratitude": "positive",
    "grief": "sad",
    "joy": "energetic",
    "love": "romantic",
    "nervousness": "calm",
    "optimism": "positive",
    "pride": "energetic",
    "realization": "calm",
    "relief": "calm",
    "remorse": "sad",
    "sadness": "sad",
    "surprise": "energetic",
    "neutral": "neutral",
}


SONG_CATALOG = {
    "English": {
        "positive": [
            ("Good Life", "OneRepublic"),
            ("Here Comes the Sun", "The Beatles"),
            ("A Sky Full of Stars", "Coldplay"),
        ],
        "energetic": [
            ("Don't Stop Me Now", "Queen"),
            ("Can't Stop the Feeling!", "Justin Timberlake"),
            ("Firework", "Katy Perry"),
        ],
        "romantic": [
            ("All of Me", "John Legend"),
            ("Perfect", "Ed Sheeran"),
            ("Just the Way You Are", "Bruno Mars"),
        ],
        "calm": [
            ("Fix You", "Coldplay"),
            ("Weightless", "Marconi Union"),
            ("The Scientist", "Coldplay"),
        ],
        "sad": [
            ("Someone Like You", "Adele"),
            ("Let Her Go", "Passenger"),
            ("Skinny Love", "Birdy"),
        ],
        "intense": [
            ("Numb", "Linkin Park"),
            ("Stronger", "Kanye West"),
            ("Since U Been Gone", "Kelly Clarkson"),
        ],
        "neutral": [
            ("Sunflower", "Post Malone & Swae Lee"),
            ("Sunday Best", "Surfaces"),
            ("Put Your Records On", "Corinne Bailey Rae"),
        ],
    },
    "Hindi": {
        "positive": [
            ("Ilahi", "Arijit Singh"),
            ("Aashayein", "KK"),
            ("Love You Zindagi", "Amit Trivedi and Jasleen Royal"),
        ],
        "energetic": [
            ("Kar Gayi Chull", "Badshah, Fazilpuria, Sukriti Kakar and Neha Kakkar"),
            ("Gallan Goodiyaan", "Yashita Sharma, Manish Kumar Tipu and Farhan Akhtar"),
            ("Zinda", "Siddharth Mahadevan"),
        ],
        "romantic": [
            ("Tum Hi Ho", "Arijit Singh"),
            ("Raabta", "Arijit Singh"),
            ("Pehla Nasha", "Udit Narayan and Sadhana Sargam"),
        ],
        "calm": [
            ("Kun Faya Kun", "A.R. Rahman, Javed Ali and Mohit Chauhan"),
            ("Iktara", "Kavita Seth"),
            ("Phir Le Aya Dil", "Arijit Singh"),
        ],
        "sad": [
            ("Channa Mereya", "Arijit Singh"),
            ("Agar Tum Saath Ho", "Alka Yagnik and Arijit Singh"),
            ("Tujhe Bhula Diya", "Mohit Chauhan, Shekhar Ravjiani and Shruti Pathak"),
        ],
        "intense": [
            ("Sadda Haq", "Mohit Chauhan"),
            ("Bhaag D.K. Bose", "Ram Sampath"),
            ("Ziddi Dil", "Vishal Dadlani"),
        ],
        "neutral": [
            ("Kabira", "Tochi Raina and Rekha Bhardwaj"),
            ("Khaabon Ke Parinday", "Alyssa Mendonsa and Mohit Chauhan"),
            ("Safarnama", "Lucky Ali"),
        ],
    },
    "Kannada": {
        "positive": [
            ("Belageddu", "Vijay Prakash"),
            ("Neene Modalu", "Sonu Nigam"),
            ("Open the Bottle", "Vijay Prakash"),
        ],
        "energetic": [
            ("Karabuu", "Chandan Shetty"),
            ("3 Peg Kannada Version", "Chandan Shetty"),
            ("Tagaru Banthu Tagaru", "Anthony Daasan"),
        ],
        "romantic": [
            ("Anisuthide", "Sonu Nigam"),
            ("Neene Neene", "Sonu Nigam"),
            ("Ondu Malebillu", "Armaan Malik and Shreya Ghoshal"),
        ],
        "calm": [
            ("Mungaru Maleye", "Sonu Nigam"),
            ("Hrudayave Bayaside Ninnane", "Sonu Nigam"),
            ("Ninna Nodalentho", "Sonu Nigam"),
        ],
        "sad": [
            ("Onde Ondu Saari", "Sonu Nigam"),
            ("Gamanisu", "Sonu Nigam"),
            ("Ninnindale", "Sonu Nigam"),
        ],
        "intense": [
            ("Dheera Dheera", "Vijay Prakash"),
            ("Yajamana Title Track", "Vijay Prakash"),
            ("Power Star", "Puneeth Rajkumar"),
        ],
        "neutral": [
            ("Sanju Mathu Geetha", "Sonu Nigam"),
            ("Ninna Snehadinda", "Shreya Ghoshal"),
            ("Male Ninthu Hoda Mele", "Sonu Nigam"),
        ],
    },
    "Tamil": {
        "positive": [
            ("Aalaporaan Thamizhan", "A.R. Rahman and Kailash Kher"),
            ("New York Nagaram", "A.R. Rahman"),
            ("Anbil Avan", "A.R. Rahman"),
        ],
        "energetic": [
            ("Vaathi Coming", "Anirudh Ravichander and Gana Balachandar"),
            ("Arabic Kuthu", "Anirudh Ravichander and Jonita Gandhi"),
            ("Why This Kolaveri Di", "Dhanush"),
        ],
        "romantic": [
            ("Munbe Vaa", "Naresh Iyer and Shreya Ghoshal"),
            ("Enna Solla Pogirai", "Shankar Mahadevan"),
            ("Vaseegara", "Bombay Jayashri"),
        ],
        "calm": [
            ("Nenjukkul Peidhidum", "Hariharan"),
            ("Thalli Pogathey", "Sid Sriram"),
            ("Pookkal Pookkum", "Roop Kumar Rathod and Harini"),
        ],
        "sad": [
            ("Kanave Kanave", "Anirudh Ravichander"),
            ("Po Nee Po", "Anirudh Ravichander and Mohit Chauhan"),
            ("Ennodu Nee Irundhaal", "Sid Sriram"),
        ],
        "intense": [
            ("Surviva", "Anirudh Ravichander"),
            ("Verithanam", "A.R. Rahman and Thalapathy Vijay"),
            ("Aaluma Doluma", "Anirudh Ravichander"),
        ],
        "neutral": [
            ("Life of Ram", "Pradeep Kumar"),
            ("Maruvaarthai", "Sid Sriram"),
            ("Kaatre En Vaasal", "P. Unnikrishnan and Kavita Krishnamurthy"),
        ],
    },
    "Telugu": {
        "positive": [
            ("Inkem Inkem Inkem Kaavaale", "Sid Sriram"),
            ("Samajavaragamana", "Sid Sriram"),
            ("Naatu Naatu", "Rahul Sipligunj and Kaala Bhairava"),
        ],
        "energetic": [
            ("Naatu Naatu", "Rahul Sipligunj and Kaala Bhairava"),
            ("Daakko Daakko Meka", "Sivam"),
            ("Blockbuster", "Shreya Ghoshal, Nakash Aziz and Simha"),
        ],
        "romantic": [
            ("Inkem Inkem Inkem Kaavaale", "Sid Sriram"),
            ("Neeli Neeli Aakasam", "Sid Sriram and Sunitha"),
            ("Vachindamma", "Sid Sriram"),
        ],
        "calm": [
            ("Priyathama Priyathama", "Chinmayi"),
            ("Undiporaadhey", "Sid Sriram"),
            ("Oosupodu", "Hemachandra"),
        ],
        "sad": [
            ("Adiga Adiga", "Sid Sriram"),
            ("Yenti Yenti", "Chinmayi"),
            ("Em Sandeham Ledu", "Kalyani Koduri and Sunitha"),
        ],
        "intense": [
            ("Saami Saami", "Mounika Yadav"),
            ("Pakka Local", "Geetha Madhuri and Sagar"),
            ("Seeti Maar", "Jaspreet Jasz and Rita"),
        ],
        "neutral": [
            ("Samajavaragamana", "Sid Sriram"),
            ("Butta Bomma", "Armaan Malik"),
            ("Choosi Chudangane", "Anurag Kulkarni and Mahati Swara Sagar"),
        ],
    },
    "Malayalam": {
        "positive": [
            ("Malare", "Vijay Yesudas"),
            ("Parayuvaan", "Sid Sriram and Neha S. Nair"),
            ("Pavizha Mazha", "K. S. Harisankar"),
        ],
        "energetic": [
            ("Jimmikki Kammal", "Vineeth Sreenivasan and Renjith Unni"),
            ("Kudukku", "Vineeth Sreenivasan"),
            ("Kalippu", "Sushin Shyam"),
        ],
        "romantic": [
            ("Malare", "Vijay Yesudas"),
            ("Uyiril Thodum", "Sooraj Santhosh and Anne Amie"),
            ("Pavizha Mazha", "K. S. Harisankar"),
        ],
        "calm": [
            ("Cherathukal", "Sithara Krishnakumar"),
            ("Mizhiyil Ninnum", "Shahabaz Aman"),
            ("Aaradhike", "Sooraj Santhosh and Madhuvanthi Narayan"),
        ],
        "sad": [
            ("Akale", "Karthik"),
            ("Cherathukal", "Sithara Krishnakumar"),
            ("Vathikkalu Vellaripravu", "Arjun Krishna and Nithya Mammen"),
        ],
        "intense": [
            ("Theerame", "K. S. Harisankar"),
            ("Kalippu", "Sushin Shyam"),
            ("Aarambhame Le", "Job Kurian"),
        ],
        "neutral": [
            ("Aaradhike", "Sooraj Santhosh and Madhuvanthi Narayan"),
            ("Puthiyoru Pathayil", "Nazriya Nazim"),
            ("Ee Shishirakaalam", "Vijay Yesudas"),
        ],
    },
    "Marathi": {
        "positive": [
            ("Zingaat", "Ajay-Atul"),
            ("Apsara Aali", "Bela Shende and Ajay-Atul"),
            ("Mala Ved Lagale", "Swapnil Bandodkar and Bela Shende"),
        ],
        "energetic": [
            ("Zingaat", "Ajay-Atul"),
            ("Bring It On", "Ajay-Atul"),
            ("Dolby Walya", "Nagesh Morvekar and Earl Edgar"),
        ],
        "romantic": [
            ("Mala Ved Lagale", "Swapnil Bandodkar and Bela Shende"),
            ("Sairat Zaala Ji", "Ajay Gogavale and Chinmayi Sripada"),
            ("Jeev Rangala", "Hariharan and Shreya Ghoshal"),
        ],
        "calm": [
            ("Kadhi Tu", "Swapnil Bandodkar"),
            ("Kitida Navyane", "Mandar Apte"),
            ("Man Udhan Varyache", "Shankar Mahadevan"),
        ],
        "sad": [
            ("Yad Lagla", "Ajay Gogavale"),
            ("Kadhi Tu", "Swapnil Bandodkar"),
            ("Jeev Rangala", "Hariharan and Shreya Ghoshal"),
        ],
        "intense": [
            ("Mauli Mauli", "Ajay Gogavale"),
            ("Deva Shree Ganesha Marathi", "Ajay-Atul"),
            ("Dolby Walya", "Nagesh Morvekar and Earl Edgar"),
        ],
        "neutral": [
            ("Man Udhan Varyache", "Shankar Mahadevan"),
            ("Tik Tik Vajate Dokyat", "Sonu Nigam and Sayali Pankaj"),
            ("Gaarva", "Milind Ingle"),
        ],
    },
    "Bengali": {
        "positive": [
            ("Bojhena Shey Bojhena", "Arijit Singh"),
            ("Tomake Chai", "Arijit Singh"),
            ("Ami Tomake Bhalobasi", "Anupam Roy"),
        ],
        "energetic": [
            ("Tumpa", "Arob Dey Chowdhuri"),
            ("Paglu", "Mika Singh"),
            ("Bolo Dugga Maiki", "Arijit Singh"),
        ],
        "romantic": [
            ("Tomake Chai", "Arijit Singh"),
            ("Bojhena Shey Bojhena", "Arijit Singh"),
            ("Amake Amar Moto Thakte Dao", "Anupam Roy"),
        ],
        "calm": [
            ("Amaro Porano Jaha Chay", "Rabindrasangeet"),
            ("Majhe Majhe Tobo", "Rabindrasangeet"),
            ("Phiriye Dao", "Miles"),
        ],
        "sad": [
            ("Amake Amar Moto Thakte Dao", "Anupam Roy"),
            ("Ekla Cholo Re", "Rabindrasangeet"),
            ("Phiriye Dao", "Miles"),
        ],
        "intense": [
            ("Bolo Dugga Maiki", "Arijit Singh"),
            ("Paglu", "Mika Singh"),
            ("Tumpa", "Arob Dey Chowdhuri"),
        ],
        "neutral": [
            ("Amaro Porano Jaha Chay", "Rabindrasangeet"),
            ("Tomake Chai", "Arijit Singh"),
            ("Majhe Majhe Tobo", "Rabindrasangeet"),
        ],
    },
    "Punjabi": {
        "positive": [
            ("Lover", "Diljit Dosanjh"),
            ("Khaab", "Akhil"),
            ("Laung Laachi", "Mannat Noor"),
        ],
        "energetic": [
            ("Proper Patola", "Diljit Dosanjh, Badshah and Aastha Gill"),
            ("Brown Munde", "AP Dhillon, Gurinder Gill and Shinda Kahlon"),
            ("3 Peg", "Sharry Mann"),
        ],
        "romantic": [
            ("Khaab", "Akhil"),
            ("Qismat", "Ammy Virk"),
            ("Sakhiyaan", "Maninder Buttar"),
        ],
        "calm": [
            ("Rabba", "Rahat Fateh Ali Khan"),
            ("Soch", "Hardy Sandhu"),
            ("Mann Bharrya", "B Praak"),
        ],
        "sad": [
            ("Mann Bharrya", "B Praak"),
            ("Qismat", "Ammy Virk"),
            ("Filhall", "B Praak"),
        ],
        "intense": [
            ("295", "Sidhu Moose Wala"),
            ("Same Beef", "Sidhu Moose Wala and Bohemia"),
            ("Excuses", "AP Dhillon, Gurinder Gill and Intense"),
        ],
        "neutral": [
            ("Lamberghini", "The Doorbeen and Ragini"),
            ("Suit Suit", "Guru Randhawa and Arjun"),
            ("High Rated Gabru", "Guru Randhawa"),
        ],
    },
    "Spanish": {
        "positive": [
            ("Vivir Mi Vida", "Marc Anthony"),
            ("Color Esperanza", "Diego Torres"),
            ("La Bicicleta", "Carlos Vives and Shakira"),
        ],
        "energetic": [
            ("Bailando", "Enrique Iglesias"),
            ("Danza Kuduro", "Don Omar and Lucenzo"),
            ("Despacito", "Luis Fonsi and Daddy Yankee"),
        ],
        "romantic": [
            ("Eres", "Cafe Tacvba"),
            ("Bachata Rosa", "Juan Luis Guerra"),
            ("Me Enamora", "Juanes"),
        ],
        "calm": [
            ("Todo Cambio", "Camila"),
            ("Corre", "Jesse and Joy"),
            ("Rayando el Sol", "Mana"),
        ],
        "sad": [
            ("Corre", "Jesse and Joy"),
            ("El Triste", "Jose Jose"),
            ("La Llorona", "Chavela Vargas"),
        ],
        "intense": [
            ("Gasolina", "Daddy Yankee"),
            ("Malamente", "Rosalia"),
            ("La Camisa Negra", "Juanes"),
        ],
        "neutral": [
            ("Bonito", "Jarabe de Palo"),
            ("Eres Para Mi", "Julieta Venegas"),
            ("Andar Conmigo", "Julieta Venegas"),
        ],
    },
    "Korean": {
        "positive": [
            ("Dynamite", "BTS"),
            ("Good Day", "IU"),
            ("Travel", "Bolbbalgan4"),
        ],
        "energetic": [
            ("Bang Bang Bang", "BIGBANG"),
            ("How You Like That", "BLACKPINK"),
            ("Fantastic Baby", "BIGBANG"),
        ],
        "romantic": [
            ("Love Scenario", "iKON"),
            ("Everytime", "Chen and Punch"),
            ("Beautiful", "Crush"),
        ],
        "calm": [
            ("Through the Night", "IU"),
            ("Spring Day", "BTS"),
            ("Breathe", "Lee Hi"),
        ],
        "sad": [
            ("Breathe", "Lee Hi"),
            ("Lonely", "Jonghyun ft. Taeyeon"),
            ("Fine", "Taeyeon"),
        ],
        "intense": [
            ("MIC Drop", "BTS"),
            ("God's Menu", "Stray Kids"),
            ("Kill This Love", "BLACKPINK"),
        ],
        "neutral": [
            ("Palette", "IU ft. G-Dragon"),
            ("Some", "Soyou and Junggigo"),
            ("Celebrity", "IU"),
        ],
    },
    "Japanese": {
        "positive": [
            ("Paprika", "Foorin"),
            ("Yume wo Kanaete Doraemon", "Mao"),
            ("Kaze ni Naru", "Ayano Tsuji"),
        ],
        "energetic": [
            ("Gurenge", "LiSA"),
            ("Peace Sign", "Kenshi Yonezu"),
            ("Racing into the Night", "YOASOBI"),
        ],
        "romantic": [
            ("First Love", "Hikaru Utada"),
            ("Pretender", "Official Hige Dandism"),
            ("Lemon", "Kenshi Yonezu"),
        ],
        "calm": [
            ("Sparkle", "RADWIMPS"),
            ("One More Time, One More Chance", "Masayoshi Yamazaki"),
            ("Sukiyaki", "Kyu Sakamoto"),
        ],
        "sad": [
            ("Lemon", "Kenshi Yonezu"),
            ("One More Time, One More Chance", "Masayoshi Yamazaki"),
            ("Orange", "7!!"),
        ],
        "intense": [
            ("Unravel", "TK from Ling Tosite Sigure"),
            ("The Rumbling", "SiM"),
            ("Kaikai Kitan", "Eve"),
        ],
        "neutral": [
            ("Blue Bird", "Ikimono Gakari"),
            ("Nandemonaiya", "RADWIMPS"),
            ("Uchiage Hanabi", "DAOKO and Kenshi Yonezu"),
        ],
    },
}


NEGATIVE_EMOTIONS = {
    "anger",
    "annoyance",
    "disappointment",
    "disapproval",
    "disgust",
    "embarrassment",
    "fear",
    "grief",
    "nervousness",
    "remorse",
    "sadness",
}


def recommend_songs(emotion, language="English", limit=3):
    language_catalog = SONG_CATALOG.get(language, SONG_CATALOG["English"])
    mood = EMOTION_TO_MOOD.get(emotion, "neutral")
    songs = language_catalog.get(mood, language_catalog["neutral"])
    return songs[:limit]


def detect_language_preference(text):
    normalized = text.lower()
    for alias, language in LANGUAGE_ALIASES.items():
        if alias in normalized:
            return language
    return None


def detect_language_from_text(text):
    script_scores = {}

    for character in text:
        code_point = ord(character)
        for language, ranges in SCRIPT_RANGES.items():
            if any(start <= code_point <= end for start, end in ranges):
                script_scores[language] = script_scores.get(language, 0) + 1

    if script_scores:
        return max(script_scores, key=script_scores.get)

    words = {
        word.strip(".,!?;:'\"()[]{}").lower()
        for word in text.split()
    }
    hint_scores = {}

    for language, hints in ROMANIZED_LANGUAGE_HINTS.items():
        score = sum(1 for hint in hints if hint in words)
        if score:
            hint_scores[language] = score

    if hint_scores:
        return max(hint_scores, key=hint_scores.get)

    return None


def choose_recommendation_language(text, selected_language="English"):
    return (
        detect_language_preference(text)
        or detect_language_from_text(text)
        or selected_language
    )


def support_message(emotion, language="English"):
    if emotion in NEGATIVE_EMOTIONS:
        return f"That sounds heavy. I picked {language} songs that match the feeling without pushing you to ignore it."
    if emotion == "neutral":
        return f"I picked a few easy-listening {language} songs for a steady mood."
    return f"That feeling has a spark to it. Here are a few {language} tracks to match it."
