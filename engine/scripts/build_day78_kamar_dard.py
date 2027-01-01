#!/usr/bin/env python3
"""Day 78 long: Kamar dard (lower back pain) ki 8 galtiyan."""
import json, pathlib

beats = []
def B(show, tts, m=None, fx=None, tag=None, **p):
    b = {"show": show, "tts": tts}
    if m: b["m"] = m
    if fx: b["fx"] = fx
    if tag: b["tag"] = tag
    if p: b["p"] = p
    beats.append(b)
def CH(n, title, tts, label="SIGN", of=8):
    beats.append({"type": "chapter", "n": n, "of": of, "label": label, "title": title, "tts": tts})
def L(show, items, tts, m=None):
    b = {"type": "list", "show": show, "items": items, "tts": tts}
    if m: b["m"] = m
    beats.append(b)
def S(value, show, tts, suf="", m=None, tag=None, **p):
    b = {"type": "stat", "value": value, "suf": suf, "show": show, "tts": tts}
    if m: b["m"] = m
    if tag: b["tag"] = tag
    if p: b["p"] = p
    beats.append(b)

# ---------- intro ----------
B("Subah uthte hi *kamar akdi* hui?", "सुबह उठते ही कमर अकड़ी हुई? झुकने में दर्द? दिन भर बैठ कर कमर टूटती है?", "bone", "warn", tag="KAMAR DARD")
S(80, "Lagbhag *80%* log zindagi mein kabhi na kabhi", "रिसर्च के हिसाब से लगभग अस्सी प्रतिशत लोगों को ज़िंदगी में कभी न कभी कमर दर्द होता है।", suf="%", m="bone", tag="RESEARCH")
B("Kamar: *33 haddiyan* + disc + muscle", "हमारी रीढ़ में तैंतीस हड्डियाँ होती हैं, उनके बीच गद्दी जैसी डिस्क, और चारों तरफ मसल्स।", "bone")
B("Disc = *shock absorber*", "डिस्क शॉक एब्ज़ॉर्बर की तरह काम करती है। झटके सहती है।", "joint", "good")
B("Muscle = kamar ki *belt*", "और पेट और कमर की मसल्स एक बेल्ट की तरह रीढ़ को सहारा देती हैं।", "muscle", "good")
B("Zyadatar dard *muscle aur aadat* se", "ज़्यादातर कमर दर्द किसी बड़ी बीमारी से नहीं, बल्कि मसल्स के खिंचाव और गलत आदतों से होता है।", "muscle", "warn")
B("Achchhi khabar: *kuch hafton* mein aksar theek", "अच्छी खबर: ज़्यादातर नया कमर दर्द कुछ हफ्तों में ठीक हो जाता है, अगर सही तरीका अपनाओ।", "clock", "good")
B("Dard ke prakaar: *akdan*, tez chubhan, pair tak", "कमर दर्द कई तरह का होता है: अकड़न, तेज़ चुभन, या कमर से पैर तक जाता दर्द, जिसे साइटिका कहते हैं।", "nerve", "warn")
B("Aaj: *8 galtiyan* + aasaan plan", "आज देखेंगे वो आठ गलतियाँ जो कमर दर्द बढ़ाती हैं, और आसान प्लान। चलो शुरू करते हैं।", "bone", "good")

# ---------- 1 baithe rehna ----------
CH(1, "Ghanton *baithe* rehna", "गलती नंबर एक: घंटों एक ही जगह बैठे रहना।", label="GALTI")
B("Office, car, sofa: *8-10 ghante*", "ऑफिस की कुर्सी, गाड़ी, सोफा, दिन में आठ दस घंटे बैठे रहना।", "clock", "warn")
B("Baithne par disc par *zyada dabaav*", "खड़े होने के मुकाबले बैठने पर, खासकर झुक कर, कमर की डिस्क पर दबाव बढ़ता है।", "joint", "x")
B("Hip ki muscle *akad* jaati hain", "और लगातार बैठने से कूल्हे की मसल्स अकड़ जाती हैं, जो कमर को खींचती हैं।", "muscle", "warn")
B("Fix: har *30-45 min* uthkar 2 min tehlo", "फिक्स: हर तीस से पैंतालीस मिनट में उठो, दो मिनट टहलो, थोड़ा स्ट्रेच करो।", "clock", "good")
B("Standing desk? *Badal badal* kar", "स्टैंडिंग डेस्क हो, तो भी घंटों खड़े मत रहो। बैठना और खड़ा होना बदलते रहो।", "bone", "good")
B("Kursi: *peeth se lagi*, pair zameen par", "कुर्सी पर पीठ टिका कर बैठो, पैर ज़मीन पर, और कमर के पीछे छोटा तकिया रखो।", "bone", "check")

# ---------- 2 jhuk kar / phone ----------
CH(2, "*Jhuk kar* baithna, phone mein gardan", "गलती नंबर दो: झुक कर बैठना और फोन में गर्दन गड़ाना।", label="GALTI")
B("Sir aage jhuka = *kai kilo* ka bojh", "सिर आगे झुकाने से गर्दन और पीठ पर कई किलो ज़्यादा बोझ पड़ता है।", "phone", "warn")
B("Kandhe gol, *kamar C shape*", "कंधे गोल, और कमर सी शेप में। मसल्स दिन भर तनाव में।", "bone", "x")
B("Laptop *godi mein*? Galti", "गोद में लैपटॉप रख कर घंटों काम करना भी बड़ी गलती है।", "phone", "x")
B("Bistar par *laet kar* phone? Aur bura", "बिस्तर पर अधलेटे हो कर घंटों फोन देखना कमर और गर्दन के लिए और बुरा है।", "bed", "x")
B("Har ghante *kandhe peeche*, chest khol", "हर घंटे कंधे पीछे घुमाओ, छाती खोलो, और गर्दन धीरे से घुमाओ।", "muscle", "good")
B("Fix: screen *aankh ki seedh* mein", "फिक्स: स्क्रीन आँख की सीध में रखो, फोन ऊपर उठा कर देखो, कंधे पीछे।", "eye", "good")

# ---------- 3 wazan uthana ----------
CH(3, "Galat tarike se *wazan uthana*", "गलती नंबर तीन: गलत तरीके से वज़न उठाना।", label="GALTI")
B("Seedhe pair, *kamar se jhukna*", "सीधे पैर रख कर कमर से झुकना और भारी चीज़ उठाना, ये मोच का सबसे आम कारण है।", "bone", "x")
B("Utha kar *ghoomna*: double khatra", "और वज़न उठा कर कमर घुमाना, डबल खतरा।", "joint", "warn")
B("Fix: *ghutne mod kar*, cheez paas", "फिक्स: घुटने मोड़ो, चीज़ को शरीर के पास रखो, पीठ सीधी, और पैरों की ताकत से उठो।", "dumbbell", "good")
B("Bhaari *bag ek kandhe* par? Galti", "एक ही कंधे पर भारी बैग टांगना भी कमर को एक तरफ झुकाता है। दोनों कंधों वाला बैग लो।", "bone", "warn")
B("Gym mein *ego lifting* nahi", "और जिम में ताकत से ज़्यादा वज़न, गलत फॉर्म के साथ, कमर की सबसे बड़ी दुश्मन है।", "dumbbell", "x")
B("Ghoomna ho toh *pair ghumao*", "मुड़ना हो तो कमर नहीं, पैर घुमाओ।", "bone", "check")

# ---------- 4 bed rest ----------
CH(4, "Dard mein *bilkul aaraam*", "गलती नंबर चार: दर्द में बिल्कुल बिस्तर पकड़ लेना।", label="GALTI")
B("Purani soch: *hafton bed rest*", "पुरानी सोच थी कि कमर दर्द में हफ्तों बिस्तर पर लेटे रहो।", "bed", "x")
B("Research: *halka active* rehna behtar", "नई रिसर्च कहती है: हल्का एक्टिव रहने वाले लोग जल्दी ठीक होते हैं।", "bed", "good", tag="RESEARCH")
B("Zyada lete raho → muscle *kamzor, akad*", "ज़्यादा लेटे रहने से मसल्स कमज़ोर और अकड़ती हैं, दर्द लंबा खिंचता है।", "muscle", "x")
B("Dard ka matlab *hamesha nuksaan* nahi", "और याद रखो, कमर में दर्द का मतलब हमेशा अंदर नुकसान नहीं होता। डर से हिलना बंद मत करो।", "brain", "good")
B("Fix: dard ki had mein *chalte raho*", "फिक्स: दर्द की हद में धीरे धीरे चलते रहो। एक दो दिन आराम ठीक है, पर हफ्ते नहीं।", "clock", "good")

# ---------- 5 core kamzor ----------
CH(5, "*Core muscle* kamzor", "गलती नंबर पाँच: पेट और कमर की कोर मसल्स कमज़ोर।", label="GALTI")
B("Kamzor belt → *reedh* par seedha bojh", "जब ये बेल्ट कमज़ोर हो, तो सारा बोझ सीधे रीढ़ और डिस्क पर पड़ता है।", "muscle", "warn")
B("Sirf *crunches* kaafi nahi", "सिर्फ क्रंचेस काफी नहीं, और गलत तरीके से किए तो उल्टा दर्द।", "dumbbell", "x")
B("Fix: *bridge, bird-dog*, plank", "फिक्स: ब्रिज, बर्ड डॉग, और छोटा प्लैंक। रोज़ दस मिनट।", "dumbbell", "good")
B("*Tairaaki, yoga*: kamar ke dost", "तैराकी, हल्का योग, और तेज़ चलना कमर के लिए बहुत अच्छे हैं।", "drop", "good")
B("Hip aur *hamstring* stretch bhi", "कूल्हे और जांघ के पीछे की मसल्स का स्ट्रेच भी कमर को आराम देता है।", "muscle", "good")
B("Dard tez ho toh *physio* se seekho", "दर्द तेज़ हो तो ये एक्सरसाइज़ पहले फिज़ियोथेरेपिस्ट से सीखो।", "bust", "check", organ="muscle")

# ---------- 6 wazan / pet ----------
CH(6, "Pet ki *charbi*, zyada wazan", "गलती नंबर छह: पेट की चर्बी और ज़्यादा वज़न।", label="GALTI")
B("Pet aage → kamar *aage kheenchti*", "पेट आगे निकले तो कमर भी आगे खिंचती है, और निचली कमर पर दबाव।", "waist", "warn", big=True)
B("Har kilo = *disc par bojh*", "हर एक्स्ट्रा किलो डिस्क और जोड़ों पर एक्स्ट्रा बोझ है।", "scale", "x")
B("*Pregnancy* mein kamar dard aam", "प्रेग्नेंसी में भी कमर दर्द आम है। इसमें एक्सरसाइज़ और दवाई डॉक्टर से पूछ कर ही।", "bust", "check", organ="bone")
B("Raat ka *heavy khaana* aur baithe rehna bhi", "और रात को भारी खाना खा कर सीधे लेट जाना भी पेट और कमर दोनों के लिए ठीक नहीं।", "plate", "x")
B("Fix: thoda sa wazan kam = *bada farak*", "फिक्स: थोड़ा सा वज़न कम करना भी कमर को बड़ा आराम देता है।", "scale", "good")

# ---------- 7 gadda / neend ----------
CH(7, "Galat *gadda*, takiya, neend", "गलती नंबर सात: गलत गद्दा, तकिया और सोने का तरीका।", label="GALTI")
B("Bahut *naram, dhansa* gadda", "बहुत नरम, बीच में धंसा हुआ गद्दा कमर को सहारा नहीं देता।", "bed", "x")
B("Pet ke bal sona = *kamar mudi*", "पेट के बल सोने से कमर और गर्दन मुड़ी रहती है।", "bed", "warn")
B("Fix: *medium* gadda, karwat ya peeth ke bal", "फिक्स: मीडियम सख्त गद्दा। करवट लो तो घुटनों के बीच तकिया, पीठ के बल हो तो घुटनों के नीचे।", "bed", "good")
B("Uthte waqt *karwat* le kar utho", "सुबह उठते समय सीधे झटके से मत उठो। पहले करवट लो, फिर हाथ के सहारे उठो।", "bed", "check")
B("Kam neend → *dard zyada* mehsoos", "और कम नींद से दर्द ज़्यादा महसूस होता है। सात घंटे सोओ।", "brain", "warn")

# ---------- 8 stress, vitamin D, painkiller ----------
CH(8, "Stress, *Vitamin D*, khud dawai", "गलती नंबर आठ: स्ट्रेस, विटामिन डी की कमी, और खुद से दवाई।", label="GALTI")
B("Stress → kandhe, kamar *tight*", "स्ट्रेस में कंधे और कमर की मसल्स अपने आप टाइट रहती हैं।", "nerve", "warn")
B("Vitamin D kam → *haddi, muscle* dard", "विटामिन डी की कमी भी हड्डियों और मसल्स में दर्द से जुड़ी है। धूप कम, तो खतरा ज़्यादा।", "sun", "warn")
B("Roz *painkiller*? Pet aur kidney par asar", "रोज़ खुद से दर्द की गोली खाना पेट और किडनी पर असर डाल सकता है। डॉक्टर की सलाह से ही लो।", "pill", "x", tag="DHYAAN DO")
B("*Smoking* bhi disc ko kamzor karti hai", "स्मोकिंग भी डिस्क तक खून का बहाव कम करती है और कमर दर्द से जुड़ी पाई गई है।", "lungs", "x")
B("*Dhoop* aur doodh-dahi: haddi ke dost", "रोज़ थोड़ी धूप, और दूध दही जैसा कैल्शियम, हड्डियों के दोस्त हैं। सप्लीमेंट डॉक्टर की सलाह से।", "sun", "good")
B("Dard *chhupao* mat, wajah dhoondho", "दर्द को गोली से दबाते रहना, और वजह न ढूँढना, भी एक गलती है।", "bust", "check", organ="muscle")

# ---------- plan ----------
CH(9, "Kamar dard ka *plan*", "अब बात करते हैं कमर दर्द के प्लान की।", label="PLAN", of=9)
L("Roz ki *aadatein*", ["Har *30-45 min* uthkar tehlo", "Screen *aankh ki seedh* mein", "Ghutne mod kar *wazan uthao*"], "रोज़ की आदतें: हर तीस से पैंतालीस मिनट उठ कर टहलो। स्क्रीन आँख की सीध में। घुटने मोड़ कर वज़न उठाओ।", "bone")
L("Roz *10 minute*", ["*Cat-cow* stretch", "*Bridge* aur bird-dog", "*Knee to chest* stretch"], "रोज़ दस मिनट: कैट काउ स्ट्रेच, ब्रिज और बर्ड डॉग, और घुटना छाती तक वाला स्ट्रेच।", "dumbbell")
L("Aur *3 aadatein*", ["Roz *30 min* walk", "Wazan thoda *kam*", "*7 ghante* neend, sahi gadda"], "और तीन आदतें: रोज़ तीस मिनट वॉक, वज़न थोड़ा कम, और सात घंटे की नींद सही गद्दे पर।", "clock")
B("Naya dard: *garam sekai*, halka chalna", "नया दर्द हो तो गरम पानी की थैली से सिकाई करो, और हल्का चलते रहो।", "drop", "good", color="#ff9a5a")
B("Ayurveda: *til ke tel* ki maalish", "आयुर्वेद में गुनगुने तिल के तेल की मालिश और सिकाई आम है। निर्गुंडी का भी ज़िक्र मिलता है। कोई भी दवा डॉक्टर की सलाह से।", "herb", tag="AYURVEDA", herb="seeds", color="#c9a23a")
B("2-4 hafte mein aaraam nahi? *Doctor, physio*", "दो से चार हफ्ते में आराम न मिले, तो डॉक्टर या फिज़ियोथेरेपिस्ट को दिखाओ।", "bust", "check", organ="muscle")
L("*Red flags*: turant doctor", ["Peshaab-mal par *control* jaana", "Pairon mein *kamzori*, sunnpan", "Bukhaar, wazan girna, *chot* ke baad dard"], "रेड फ्लैग, तुरंत डॉक्टर: पेशाब या मल पर कंट्रोल जाना, पैरों में कमज़ोरी या सुन्नपन, बुखार, बिना वजह वज़न गिरना, या गिरने और चोट के बाद दर्द।", "nerve")
B("Kamar ko *hilao*, woh theek hogi", "याद रखो, कमर को आराम नहीं, सही हरकत चाहिए।", "bone", "good")
beats.append({"type": "comments", "show": "Tumhara kamar dard *kab* badhta hai?", "lines": ["Office mein baith kar 💻", "Subah uthte hi", "Wazan uthane par"], "tts": "तुम्हारा कमर दर्द कब सबसे ज़्यादा बढ़ता है? कमेंट में बताओ।", "m": "bone"})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो काम का लगा तो लाइक करो, शेयर करो, और ऐसी और वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day78_kamar_dard", "day": 78, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Tez ya lamba dard ho toh doctor se milein. Dawai doctor ki salah se.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day78_kamar_dard.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
print(f"beats={len(beats)} words={sum(len(b['tts'].split()) for b in beats)} -> {out}")
