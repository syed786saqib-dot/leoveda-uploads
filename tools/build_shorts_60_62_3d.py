"""3D-organ doc shorts (style doc3d) for Days 60-62, Edge Madhur voice."""
import json, re

def B(show, tts, vis="o3d", **p):
    d = {"say": re.sub(r"\*", "", show), "show": show, "tts": tts, "vis": vis}
    d.update(p)
    return d

def O(show, tts, m, fx="", tag=None, **p):
    return B(show, tts, "o3d", m=m, fx=fx, tags=[[tag, 400, 720]] if tag else [], **p)

FOLLOW = B("Aisi research wali health tips ke liye, *follow* karo Leoveda!", "ऐसी रिसर्च वाली हेल्थ टिप्स के लिए, फ़ॉलो करो लियोवेदा!", "follow")

bp = {
    "id": "high_bp_silent", "style": "doc3d", "title": "High BP: Chupchaap Maarne Wali Bimari", "slug": "High_BP_Silent_3D",
    "post_caption": "High BP ko 'Silent Killer' kyun kehte hain? 🩺❤️\n\nKyunki zyaadatar logon mein iske koi khaas lakshan nahi hote. India mein bahut se logon ko pata hi nahi ki unka BP high hai.\n\n🔬 Andar kya hota hai:\n❤️ Dil ko har dhadkan par zyada zor lagana padta hai\n🧠 Dimaag ki naso par dabaav → stroke ka risk\n🫘 Kidney ki chhoti naso ko nuksaan\n👁️ Aankhon ki naso par asar\n\n📏 Normal: lagbhag 120/80 se kam. 130/80 ya usse upar baar baar aaye toh doctor se milo. (Guidelines alag ho sakti hain)\n\n✅ Leoveda Fix:\n1️⃣ Namak kam: din bhar mein 5 gram (1 chammach) se kam (WHO)\n2️⃣ Achaar, papad, namkeen, packet food kam\n3️⃣ Roz 30 minute walk\n4️⃣ Wazan aur pet kam\n5️⃣ Sharaab aur cigarette band\n6️⃣ Saal mein ek baar BP check (30+ ho toh zaroor)\n⚠️ BP ki dawai khud se band mat karo\n\nTumne aakhri baar BP kab check karaya? Comment karo 👇\n\nFollow @leoveda_official 🌿",
    "hashtags": ["#Leoveda", "#HighBP", "#BloodPressure", "#Hypertension", "#HeartHealth", "#HealthTipsHindi", "#3DAnimation", "#ReelsIndia", "#YouTubeShorts"],
    "beats": [
        O("Ek bimari jo *bina awaaz* ke, saalon tak body ko nuksaan karti rehti hai.", "एक बीमारी जो बिना आवाज़ के, सालों तक बॉडी को नुक़सान करती रहती है।", "heart", "warn", "SILENT KILLER"),
        O("*High BP*. Zyaadatar logon mein iske koi khaas lakshan hi nahi hote.", "हाई बीपी। ज़्यादातर लोगों में इसके कोई ख़ास लक्षण ही नहीं होते।", "heart", "x", "KOI LAKSHAN NAHI"),
        O("Isliye India mein bahut log jaante hi nahi ki unka *BP high* hai.", "इसलिए इंडिया में बहुत लोग जानते ही नहीं कि उनका बीपी हाई है।", "brain", "", "PATA HI NAHI"),
        O("BP matlab, khoon *naso ki deewaar* par kitna zor lagata hai.", "बीपी मतलब, खून नसों की दीवार पर कितना ज़ोर लगाता है।", "cells", "", "NASO PE ZOR"),
        O("BP high ho, toh *dil* ko har dhadkan par zyada mehnat karni padti hai.", "बीपी हाई हो, तो दिल को हर धड़कन पर ज़्यादा मेहनत करनी पड़ती है।", "heart", "warn", "DIL PE LOAD"),
        O("Dimaag ki naso par dabaav. Saalon baad *stroke* ka risk.", "दिमाग़ की नसों पर दबाव। सालों बाद स्ट्रोक का रिस्क।", "brain", "warn,x", "STROKE RISK"),
        O("*Kidney* ki chhoti chhoti naso ko bhi dheere dheere nuksaan.", "किडनी की छोटी छोटी नसों को भी धीरे धीरे नुक़सान।", "kidney", "warn", "KIDNEY DAMAGE"),
        O("Aur *aankhon* ki naso par bhi asar pad sakta hai.", "और आँखों की नसों पर भी असर पड़ सकता है।", "eye", "warn", "AANKH PE ASAR"),
        O("Sabse badi wajah? *Zyada namak*. Achaar, papad, namkeen, packet wala khaana.", "सबसे बड़ी वजह? ज़्यादा नमक। अचार, पापड़, नमकीन, पैकेट वाला खाना।", "salt", "warn", "ZYADA NAMAK"),
        O("WHO kehta hai, din bhar mein *paanch gram* se kam namak. Yaani lagbhag ek chammach.", "डब्ल्यू एच ओ कहता है, दिन भर में पाँच ग्राम से कम नमक। यानी लगभग एक चम्मच।", "salt", "check", "< 5 GRAM / DIN"),
        O("Baaki wajah: *pet ki charbi*, stress, kam neend, sharaab aur cigarette.", "बाकी वजह: पेट की चर्बी, स्ट्रेस, कम नींद, शराब और सिगरेट।", "waist", "warn", "AUR WAJAH"),
        O("Fix: roz *tees minute* tez walk. BP par iska seedha asar dikha hai.", "फ़िक्स: रोज़ तीस मिनट तेज़ वॉक। बीपी पर इसका सीधा असर दिखा है।", "heart", "good", "30 MIN WALK"),
        O("Khaane mein *sabzi, phal, daal* zyada. Inme potassium hota hai, jo BP ko sambhaalta hai.", "खाने में सब्ज़ी, फल, दाल ज़्यादा। इनमें पोटैशियम होता है, जो बीपी को संभालता है।", "herb", "good", "SABZI + PHAL"),
        O("Tees ke baad, saal mein kam se kam *ek baar* BP zaroor check karao.", "तीस के बाद, साल में कम से कम एक बार बीपी ज़रूर चेक कराओ।", "clock", "check", "SAAL MEIN 1 BAAR", time="09:00"),
        O("Aur BP ki dawai chal rahi hai, toh use *khud se band* mat karna.", "और बीपी की दवाई चल रही है, तो उसे ख़ुद से बंद मत करना।", "pill", "x", "DAWAI BAND NAHI"),
        B("Tumne aakhri baar *BP kab* check karaya? Comment karo.", "तुमने आख़िरी बार बीपी कब चेक कराया? कमेंट करो।", "comments"),
        FOLLOW,
    ],
}

knee = {
    "id": "knee_pain_30", "style": "doc3d", "title": "Ghutno Ka Dard: 30 Ke Baad Kyun?", "slug": "Knee_Pain_3D",
    "post_caption": "Seedhiyan chadhte waqt ghutne mein dard? Uthte baithte 'kat kat' ki awaaz? 🦵\n\n🔬 Ghutne ke andar:\n🦴 Haddiyon ke sire par chikni parat hoti hai: cartilage. Ye cushion ka kaam karta hai.\n⚖️ Har 1 kilo extra wazan, chalte waqt ghutne par kai kilo ka extra load banta hai.\n💪 Jaangh ki muscles (quadriceps) kamzor → saara load ghutne par.\n🪑 Din bhar baithna, zameen par paalthi, galat joote bhi asar dalte hain.\n\n✅ Leoveda Fix:\n1️⃣ Wazan kam = ghutno ko sabse bada aaram\n2️⃣ Jaangh mazboot karo: wall sit, chair squat, seedha pair uthana\n3️⃣ Roz walk, cycling, swimming (low impact)\n4️⃣ Har 30-45 minute mein utho, ghutne hilao\n5️⃣ Doodh, dahi, dhoop (calcium + vitamin D)\n🌿 Ayurveda: haldi wala doodh aur til ke tel ki halki maalish\n\n⚠️ Sujan, laal pan, ghutna lock hona ya chot ke baad dard → doctor ko dikhao\n\nTumhare ghutne kat kat karte hain? Comment karo 👇\n\nFollow @leoveda_official 🌿",
    "hashtags": ["#Leoveda", "#KneePain", "#GhutnoKaDard", "#JointPain", "#Arthritis", "#HealthTipsHindi", "#3DAnimation", "#ReelsIndia", "#YouTubeShorts"],
    "beats": [
        O("Seedhiyan chadhte waqt *ghutne mein dard*? Uthte baithte kat kat ki awaaz?", "सीढ़ियाँ चढ़ते वक़्त घुटने में दर्द? उठते बैठते कट कट की आवाज़?", "joint", "warn", "GHUTNE MEIN DARD"),
        O("Ab ye sirf buzurgon ki problem nahi. *Tees ke baad* bhi bahut aam ho gayi hai.", "अब ये सिर्फ़ बुज़ुर्गों की प्रॉब्लम नहीं। तीस के बाद भी बहुत आम हो गई है।", "bone", "", "30+ PROBLEM"),
        O("Ghutne ke andar, haddiyon ke sire par ek *chikni parat* hoti hai. Cartilage.", "घुटने के अंदर, हड्डियों के सिरे पर एक चिकनी परत होती है। कार्टिलेज।", "joint", "good", "CARTILAGE"),
        O("Ye *cushion* ka kaam karta hai, taaki haddi haddi se na ragde.", "ये कुशन का काम करता है, ताकि हड्डी हड्डी से न रगड़े।", "joint", "good", "CUSHION"),
        O("Saalon ke load se ye parat *ghisne* lagti hai. Aur ghutna sukha sukha sa ho jaata hai.", "सालों के लोड से ये परत घिसने लगती है। और घुटना सूखा सूखा सा हो जाता है।", "joint", "warn", "GHISAAI"),
        O("Sabse badi wajah? *Extra wazan*. Chalte waqt har ek kilo, ghutne par kai kilo ka load banta hai.", "सबसे बड़ी वजह? एक्स्ट्रा वज़न। चलते वक़्त हर एक किलो, घुटने पर कई किलो का लोड बनता है।", "scale", "warn", "1 KG = KAI KG LOAD"),
        O("Doosri wajah: *jaangh ki kamzor muscles*. Muscle kamzor, toh saara jhatka ghutna jhelta hai.", "दूसरी वजह: जाँघ की कमज़ोर मसल्स। मसल कमज़ोर, तो सारा झटका घुटना झेलता है।", "muscle", "warn", "KAMZOR JAANGH"),
        O("Teesri: din bhar *kursi par baithna*. Ghutne akad jaate hain.", "तीसरी: दिन भर कुर्सी पर बैठना। घुटने अकड़ जाते हैं।", "clock", "", "DIN BHAR BAITHNA", time="15:00"),
        O("Aur haddiyon ke liye zaroori *vitamin D aur calcium* ki kami.", "और हड्डियों के लिए ज़रूरी विटामिन डी और कैल्शियम की कमी।", "bone", "warn", "VIT D + CALCIUM"),
        O("Fix number ek: *wazan kam*. Paanch kilo kam, aur ghutno ko bahut bada aaram.", "फ़िक्स नंबर एक: वज़न कम। पाँच किलो कम, और घुटनों को बहुत बड़ा आराम।", "scale", "good", "WAZAN KAM"),
        O("Do: jaangh mazboot karo. *Wall sit*, kursi se uthna baithna, lete lete seedha pair uthana.", "दो: जाँघ मज़बूत करो। वॉल सिट, कुर्सी से उठना बैठना, लेटे लेटे सीधा पैर उठाना।", "muscle", "good", "JAANGH MAZBOOT"),
        O("Teen: roz *walk*, cycling ya swimming. Ghutne ko hilna pasand hai.", "तीन: रोज़ वॉक, साइकिलिंग या स्विमिंग। घुटने को हिलना पसंद है।", "joint", "good,check", "MOVEMENT"),
        O("Chaar: *doodh, dahi* aur subah ki dhoop.", "चार: दूध, दही और सुबह की धूप।", "glass", "warm,good", "DOODH + DHOOP"),
        O("Ayurveda mein *haldi wala doodh*, aur til ke tel ki halki maalish ko faydemand maana gaya hai.", "आयुर्वेद में हल्दी वाला दूध, और तिल के तेल की हल्की मालिश को फ़ायदेमंद माना गया है।", "herb", "good", "HALDI + TIL TEL", color="#E0A82E"),
        O("Par ghutne mein *sujan*, laal pan, ya chot ke baad dard ho, toh doctor ko zaroor dikhao.", "पर घुटने में सूजन, लाल पन, या चोट के बाद दर्द हो, तो डॉक्टर को ज़रूर दिखाओ।", "pill", "check", "DOCTOR KO DIKHAO"),
        B("Tumhare ghutne bhi *kat kat* karte hain? Comment karo.", "तुम्हारे घुटने भी कट कट करते हैं? कमेंट करो।", "comments"),
        FOLLOW,
    ],
}

water = {
    "id": "dehydration_signs", "style": "doc3d", "title": "Paani Kam Peene Ke 6 Signs", "slug": "Dehydration_Signs_3D",
    "post_caption": "Pyaas nahi lagti, toh paani nahi peete? 💧 Body ye 6 signal deti hai:\n\n1️⃣ Gaadha peela peshaab\n2️⃣ Dopahar mein sar dard\n3️⃣ Thakaan aur dhyaan na lagna\n4️⃣ Kabz\n5️⃣ Sukha muh, sukhe hoth, muh se badbu\n6️⃣ Meetha khaane ka mann (kai baar pyaas ko bhookh samajh lete hain)\n\n🔬 Lambe samay tak kam paani → kidney stone ka risk badhta hai.\n\n✅ Leoveda Fix:\n💧 Peshaab ka rang halka peela ho, bas itna kaafi\n💧 Uthte hi 1-2 glass paani\n💧 Har meal ke saath 1 glass\n💧 Bottle hamesha paas\n🥒 Kheera, tarbooz, chhaas, nariyal paani bhi gin-te hain\n⚠️ Kidney ya dil ki bimari ho toh paani kitna peena hai, doctor se poochho\n\nTum din mein kitne glass paani peete ho? Comment karo 👇\n\nFollow @leoveda_official 🌿",
    "hashtags": ["#Leoveda", "#Dehydration", "#DrinkWater", "#PaaniPiyo", "#KidneyHealth", "#HealthTipsHindi", "#3DAnimation", "#ReelsIndia", "#YouTubeShorts"],
    "beats": [
        O("Pyaas nahi lagti, toh paani nahi peete? Body tab bhi *signal* de rahi hoti hai.", "प्यास नहीं लगती, तो पानी नहीं पीते? बॉडी तब भी सिग्नल दे रही होती है।", "glass", "shrink", "PYAAS NAHI?"),
        O("Hamari body ka *lagbhag aadhe se zyada* hissa paani hai.", "हमारी बॉडी का लगभग आधे से ज़्यादा हिस्सा पानी है।", "drop", "", "BODY = PAANI", color="#3B8FD9"),
        O("Sign number ek: *gaadha peela peshaab*. Kidney paani bachaane ki koshish kar rahi hai.", "साइन नंबर एक: गाढ़ा पीला पेशाब। किडनी पानी बचाने की कोशिश कर रही है।", "kidney", "warn", "1. GAADHA PEELA"),
        O("Sign do: dopahar ke baad *sar dard*.", "साइन दो: दोपहर के बाद सर दर्द।", "brain", "warn", "2. SAR DARD"),
        B("Sign teen: *thakaan* aur dhyaan na lagna. Halki si paani ki kami bhi focus girati hai.", "साइन तीन: थकान और ध्यान न लगना। हल्की सी पानी की कमी भी फ़ोकस गिराती है।", "o3d", m="battery", **{"from": 0.8, "to": 0.3, "label": "3. THAKAAN"}),
        O("Sign chaar: *kabz*. Aant ko khaana aage badhaane ke liye paani chahiye.", "साइन चार: कब्ज़। आँत को खाना आगे बढ़ाने के लिए पानी चाहिए।", "intestine", "warn", "4. KABZ"),
        O("Sign paanch: *sukha muh*, phate hoth, aur muh se badbu.", "साइन पाँच: सूखा मुँह, फटे होंठ, और मुँह से बदबू।", "drop", "warn", "5. SUKHA MUH", color="#c98b5a"),
        O("Sign chhe: achaanak *meetha khaane* ka mann. Kai baar hum pyaas ko bhookh samajh lete hain.", "साइन छह: अचानक मीठा खाने का मन। कई बार हम प्यास को भूख समझ लेते हैं।", "sugar", "x", "6. CRAVING"),
        O("Aur lambe samay tak kam paani, *kidney stone* ka risk badhata hai.", "और लंबे समय तक कम पानी, किडनी स्टोन का रिस्क बढ़ाता है।", "kidney", "stone,warn", "STONE RISK"),
        O("Toh kitna piyein? Sabse aasaan test: *peshaab ka rang* halka peela ho. Bas.", "तो कितना पियें? सबसे आसान टेस्ट: पेशाब का रंग हल्का पीला हो। बस।", "kidney", "good,check", "HALKA PEELA = OK"),
        O("Garmi, paseena aur exercise mein, *zyada* paani chahiye.", "गर्मी, पसीना और एक्सरसाइज़ में, ज़्यादा पानी चाहिए।", "muscle", "", "GARMI = ZYADA"),
        O("Fix: uthte hi *ek se do glass*, aur har meal ke saath ek glass.", "फ़िक्स: उठते ही एक से दो ग्लास, और हर मील के साथ एक ग्लास।", "glass", "good", "1-2 GLASS SUBAH"),
        O("Bottle hamesha *paas* rakho. Dikhegi, toh peeyoge.", "बोतल हमेशा पास रखो। दिखेगी, तो पियोगे।", "glass", "good", "BOTTLE PAAS"),
        O("*Kheera, tarbooz*, chhaas aur nariyal paani se bhi paani milta hai.", "खीरा, तरबूज़, छाछ और नारियल पानी से भी पानी मिलता है।", "herb", "good", "PAANI WALA KHAANA"),
        O("Bas, kidney ya dil ki bimari ho, toh *kitna paani*, ye doctor se poochho.", "बस, किडनी या दिल की बीमारी हो, तो कितना पानी, ये डॉक्टर से पूछो।", "pill", "check", "DOCTOR SE POOCHHO"),
        B("Tum din mein *kitne glass* paani peete ho? Comment karo.", "तुम दिन में कितने ग्लास पानी पीते हो? कमेंट करो।", "comments"),
        FOLLOW,
    ],
}

if __name__ == "__main__":
    path = "/home/user/topics_viral.json"
    data = json.load(open(path))
    new = [bp, knee, water]
    ids = {t["id"] for t in new}
    data = [t for t in data if t["id"] not in ids] + new
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
    for t in new:
        print(t["id"], len(t["beats"]), sum(len(b["say"].split()) for b in t["beats"]))
