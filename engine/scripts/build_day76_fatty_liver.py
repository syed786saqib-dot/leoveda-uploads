#!/usr/bin/env python3
"""Day 76 long: Fatty liver ke 8 signs aur kaise theek kare."""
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

LIV = {}
# ---------- intro ----------
B("Sharab nahi peete, phir bhi *fatty liver*?", "शराब नहीं पीते, फिर भी अल्ट्रासाउंड में फैटी लिवर आया? तुम अकेले नहीं हो।", "liver", "warn", tag="FATTY LIVER")
S(38, "India mein lagbhag *38%* bade logon mein", "भारतीय स्टडीज़ के रिव्यू के हिसाब से लगभग अड़तीस प्रतिशत बड़े लोगों में बिना शराब वाला फैटी लिवर है।", suf="%", m="liver", tag="RESEARCH")
B("Liver: body ki *factory*", "लिवर शरीर की फैक्ट्री है। खाना प्रोसेस करना, ज़हर साफ करना, ऊर्जा जमा करना, सब यही करता है।", "liver", "good")
B("Zyada cheeni, calorie → liver mein *charbi*", "जब हम ज़रूरत से ज़्यादा चीनी और कैलोरी खाते हैं, तो लिवर उसे चर्बी बना कर अपने अंदर ही जमा करने लगता है।", "fat", "warn")
B("5% se zyada charbi = *fatty liver*", "जब लिवर के वज़न का पाँच प्रतिशत से ज़्यादा हिस्सा चर्बी हो जाए, तो उसे फैटी लिवर कहते हैं।", "liver", "warn")
B("Aage: *sujan*, phir sakht liver", "ध्यान न दो तो आगे लिवर में सूजन, फिर सख्ती, यानी फाइब्रोसिस, और बहुत आगे सिरोसिस हो सकता है।", "liver", "x")
B("Achchhi khabar: *shuru mein theek* ho sakta hai", "अच्छी खबर: शुरुआती फैटी लिवर अक्सर लाइफस्टाइल बदलने से काफी हद तक ठीक हो सकता है।", "liver", "good")
B("Naya naam: *MASLD*", "डॉक्टर अब इसे एमएएसएलडी भी कहते हैं, यानी मेटाबॉलिज़्म से जुड़ा फैटी लिवर।", "liver")
B("Aaj: *8 signs* + theek karne ka plan", "आज देखेंगे फैटी लिवर के आठ साइन, और इसे ठीक करने का आसान प्लान। चलो शुरू करते हैं।", "liver", "good")

# ---------- 1 pet ki charbi ----------
CH(1, "Pet ki *charbi*, badhti kamar", "साइन नंबर एक: पेट की चर्बी और बढ़ती कमर।")
B("Haath-pair patle, *pet bahar*?", "हाथ पैर पतले, लेकिन पेट बाहर? ये अंदर की चर्बी का संकेत है।", "waist", "warn", big=True)
B("Andar ki charbi seedhe *liver* tak", "पेट के अंदर की चर्बी से निकलने वाला फैट सीधे लिवर तक पहुँचता है।", "fat", "x")
B("Wazan normal ho tab bhi *ho sakta* hai", "भारतीयों में वज़न नॉर्मल होने पर भी पेट की चर्बी और फैटी लिवर हो सकता है।", "scale", "warn")
B("Fructose aur *cold drink* seedhe liver mein charbi", "कोल्ड ड्रिंक और पैकेट जूस का फ्रुक्टोज़ सीधे लिवर में जा कर चर्बी बनता है।", "sugar", "x")
B("Kamar naapo: mard *90 cm*, aurat *80 cm*", "कमर नापो। मर्दों में नब्बे सेंटीमीटर और औरतों में अस्सी सेंटीमीटर से ज़्यादा हो, तो ध्यान दो।", "waist", "check")

# ---------- 2 thakaan ----------
CH(2, "Bina wajah *thakaan*", "साइन नंबर दो: बिना वजह थकान।")
B("Neend poori, phir bhi *susti**", "नींद पूरी, फिर भी दिन भर सुस्ती और भारीपन।", "battery", "warn", **{"from": 0.7, "to": 0.2})
B("Liver ka kaam bigde → *energy* bigde", "लिवर ऊर्जा को जमा करने और छोड़ने का काम करता है। ये बिगड़े, तो थकान लगती है।", "liver", "warn")
B("Dhyaan na lagna, *bhaari sir*", "कुछ लोगों को ध्यान न लगना और सिर भारी रहना भी महसूस होता है।", "brain", "warn")
B("Raat ko *kharraate*? Sleep apnea bhi jude", "रात को ज़ोर के खर्राटे और साँस रुकना, यानी स्लीप एपनिया, भी फैटी लिवर से जुड़ा पाया गया है।", "bed", "night")
B("Thakaan ki kai wajah, *jaanch* zaroori", "थकान की कई वजहें होती हैं, इसलिए अंदाज़ा नहीं, जाँच ज़रूरी है।", "drop", "check")

# ---------- 3 daayi taraf bhaaripan ----------
CH(3, "Pet mein *daayi taraf* bhaaripan", "साइन नंबर तीन: पेट में दाईं तरफ ऊपर भारीपन।")
B("Pasliyon ke neeche *daayi taraf*", "लिवर पेट में दाईं तरफ, पसलियों के नीचे होता है।", "liver")
B("Liver phoole toh *halka dard*, bhaaripan", "जब लिवर में चर्बी से वो थोड़ा फूल जाता है, तो वहाँ हल्का दर्द या भारीपन महसूस हो सकता है।", "liver", "warn")
B("Zyadatar logon mein *koi dard nahi*", "लेकिन याद रखो, ज़्यादातर लोगों में फैटी लिवर में कोई दर्द नहीं होता। ये चुपचाप बढ़ता है।", "clock", "warn")
B("Khaane ke baad *pet phoolna*, gas", "कुछ लोगों को खाने के बाद पेट फूलना और भारीपन भी लगता है, हालाँकि इसकी और भी वजहें हो सकती हैं।", "stomach", "warn")
B("Tez dard + bukhaar = *turant doctor*", "अगर तेज़ दर्द, बुखार या उल्टी हो, तो ये कुछ और हो सकता है। तुरंत डॉक्टर को दिखाओ।", "bust", "check", organ="liver")

# ---------- 4 kaale dhabbe ----------
CH(4, "Gardan par *kaale dhabbe*", "साइन नंबर चार: गर्दन और बगल में काले धब्बे।")
B("Gardan ke peeche *kaali, mote* skin", "गर्दन के पीछे या बगल में काली, मोटी, मखमली त्वचा?", "bust", "warn")
B("Ye *insulin resistance* ka sign", "ये इंसुलिन रेज़िस्टेंस का संकेत है।", "hormone", "warn", color="#3fb2ff")
B("Skin tags: *chhote masse*", "गर्दन और बगल में छोटे छोटे मस्से जैसे स्किन टैग भी इंसुलिन रेज़िस्टेंस से जुड़े होते हैं।", "bust", "warn")
B("Fix shuru: *meetha aur maida* kam", "यहीं से फिक्स शुरू होता है: मीठा और मैदा कम।", "sugar", "check")
B("Insulin resistance = fatty liver ki *jad*", "और इंसुलिन रेज़िस्टेंस ही फैटी लिवर की सबसे बड़ी जड़ है। इंसुलिन ठीक से काम न करे, तो लिवर और चर्बी बनाता है।", "liver", "x")

# ---------- 5 SGPT ----------
CH(5, "Report mein *SGPT* badha", "साइन नंबर पाँच: रिपोर्ट में एसजीपीटी, यानी एएलटी बढ़ा हुआ।")
B("*LFT* test: liver ka report card", "एलएफटी यानी लिवर फंक्शन टेस्ट, लिवर का रिपोर्ट कार्ड है।", "drop", color="#e8a317")
B("SGPT badha = liver cells *pareshaan*", "एसजीपीटी या एएलटी बढ़ा हो, तो लिवर के सेल्स पर दबाव का संकेत है।", "cells", "warn", color="#e8a317")
B("Lekin *normal SGPT* mein bhi fatty liver ho sakta", "लेकिन ध्यान दो, एसजीपीटी नॉर्मल हो, तब भी फैटी लिवर हो सकता है।", "drop", "warn")
B("SGOT, GGT bhi *dekhte* hain", "डॉक्टर एसजीओटी, जीजीटी जैसी और वैल्यू भी साथ में देखते हैं।", "drop", color="#e8a317")
B("Report *doctor* ko dikhao, khud mat padho", "रिपोर्ट हमेशा डॉक्टर को दिखाओ, इंटरनेट से खुद डायग्नोसिस मत करो।", "bust", "check", organ="liver")

# ---------- 6 ultrasound ----------
CH(6, "Ultrasound mein *grade*", "साइन नंबर छह: अल्ट्रासाउंड में फैटी लिवर ग्रेड।")
B("Grade 1, 2, 3: *charbi kitni*", "अल्ट्रासाउंड में ग्रेड एक, दो, तीन, बताता है कि लिवर में चर्बी लगभग कितनी है।", "liver")
B("Grade 1 bhi *warning* hai", "ग्रेड वन को हल्के में मत लो। ये शुरुआती चेतावनी है, और यही ठीक करने का सबसे अच्छा समय है।", "liver", "warn")
B("Aksar *kisi aur* test mein pakda jaata", "ज़्यादातर लोगों में फैटी लिवर किसी और वजह से कराए गए अल्ट्रासाउंड में पकड़ा जाता है।", "liver")
B("Report aaye toh *ghabrao mat*, plan banao", "रिपोर्ट आए तो घबराओ मत, डॉक्टर के साथ प्लान बनाओ।", "bust", "good", organ="liver")
B("Sakhti check: *FibroScan*", "लिवर कितना सख्त हुआ, ये जानने के लिए डॉक्टर फाइब्रोस्कैन जैसा टेस्ट बता सकते हैं।", "gauge", "check", to=0.4)

# ---------- 7 sugar, TG ----------
CH(7, "Sugar, *triglyceride*, BP high", "साइन नंबर सात: शुगर, ट्राइग्लिसराइड और बीपी हाई।")
B("Ye sab *ek parivaar*", "शुगर, बीपी, ट्राइग्लिसराइड, पेट की चर्बी, और फैटी लिवर अक्सर साथ आते हैं।", "cells", "warn", color="#d62839")
B("Diabetes walon mein fatty liver *bahut aam*", "डायबिटीज़ वालों में फैटी लिवर बहुत आम है, और जल्दी बढ़ सकता है।", "sugar", "warn")
B("Fatty liver = *dil ka khatra* bhi", "और फैटी लिवर वालों में दिल की बीमारी का खतरा भी बढ़ता है।", "heart", "warn")
B("*Thyroid* kam bhi ek wajah", "थायरॉइड कम होना भी फैटी लिवर से जुड़ा हो सकता है।", "hormone", color="#3fb2ff")
B("Ek mile toh *baaki bhi* check karo", "इसलिए इनमें से एक भी मिले, तो बाकी सब भी चेक करवाओ।", "drop", "check")

# ---------- 8 late signs ----------
CH(8, "Der wale *khatre ke* signs", "साइन नंबर आठ: देर वाले खतरे के साइन।")
B("Aankh, skin *peeli*", "आँखें या त्वचा पीली होना।", "eye", "warn", tag="RED FLAG")
B("Pet mein *paani*, pairon mein sujan", "पेट में पानी भरना, पैरों में सूजन।", "liver", "x")
B("Khoon ki ulti, *kaala* mal, behoshi", "खून की उल्टी, काला मल, या बहुत भ्रम और बेहोशी।", "drop", "warn", color="#d62839")
B("Bahut *khujli*, aasaani se neel padna", "बहुत खुजली, या आसानी से नील पड़ना भी लिवर की कमज़ोरी का संकेत हो सकता है।", "cells", "warn", color="#6b4ea8")
B("Ye dikhein toh *turant hospital*", "ये साइन लिवर के बहुत ज़्यादा नुकसान के हो सकते हैं। ऐसा हो, तो तुरंत अस्पताल जाओ।", "bust", "warn", organ="liver")

# ---------- plan ----------
CH(9, "Fatty liver ka *plan*", "अब बात करते हैं फैटी लिवर ठीक करने के प्लान की।", label="PLAN", of=9)
S(10, "Wazan *7-10%* kam → liver ki charbi kaafi kam", "रिसर्च में वज़न सात से दस प्रतिशत कम करने से लिवर की चर्बी और सूजन काफी कम हुई।", suf="%", m="scale", tag="RESEARCH")
B("Jaise *80 kg* → 6-8 kg kam", "जैसे अस्सी किलो हो, तो छह से आठ किलो कम करना। धीरे धीरे, महीने में दो तीन किलो।", "scale", "good")
L("Kya *band ya kam*", ["*Sharab*: bilkul band", "Cold drink, mithai, *packet juice*", "Maida, *tali* cheezein"], "क्या बंद या कम करो: शराब बिल्कुल बंद। कोल्ड ड्रिंक, मिठाई, पैकेट जूस। मैदा और तली चीज़ें।", "liver")
L("Kya *badhao*", ["Sabzi, dal, *saabut anaaj*", "Protein: *dal, dahi, paneer, anda*", "Phal: *saabut*, juice nahi"], "क्या बढ़ाओ: सब्ज़ी, दाल, साबुत अनाज। प्रोटीन के लिए दाल, दही, पनीर, अंडा। और फल साबुत, जूस नहीं।", "plate")
L("*Exercise*", ["Hafte mein *150 min* tez chalna", "Hafte mein *2 din* weight/strength", "Wazan na ghate tab bhi *fayda*"], "एक्सरसाइज़: हफ्ते में डेढ़ सौ मिनट तेज़ चलना, हफ्ते में दो दिन स्ट्रेंथ ट्रेनिंग। वज़न न घटे, तब भी लिवर को फायदा होता है।", "dumbbell")
B("Coffee? *Bina cheeni*, kuch research mein fayda", "कुछ रिसर्च में बिना चीनी वाली कॉफी पीने वालों में लिवर का बेहतर हाल दिखा। लेकिन ये ज़रूरी नहीं, और ज़्यादा मत पियो।", "chai", "good")
B("Khaana *dheere* aur samay par", "खाना धीरे खाओ, समय पर खाओ, और रात को देर से भारी डिनर मत करो।", "clock", "good")
B("Raat ko *7 ghante* neend", "और रात को सात घंटे की नींद। कम नींद भी इंसुलिन बिगाड़ती है।", "bed", "night")
B("Ayurveda: *bhumi amla, kutki* ka zikr", "आयुर्वेद में भूमि आंवला और कुटकी का ज़िक्र मिलता है, लेकिन इन पर रिसर्च अभी कम है।", "herb", tag="AYURVEDA", herb="leaf")
B("Liver detox *supplement*? Saavdhaan!", "सावधान: बाज़ार के कुछ लिवर डिटॉक्स और हर्बल सप्लीमेंट खुद लिवर को नुकसान पहुँचा सकते हैं। कुछ भी डॉक्टर की सलाह से ही लो।", "pill", "warn", tag="DHYAAN DO")
B("Har *6-12 mahine* jaanch", "हर छह से बारह महीने में एलएफटी और ज़रूरत हो तो अल्ट्रासाउंड, डॉक्टर के हिसाब से।", "clock", "check")
B("Painkiller, paracetamol: *dose se zyada nahi*", "दर्द की दवाइयाँ, खासकर पैरासिटामोल, कभी भी बताई गई डोज़ से ज़्यादा मत लो।", "pill", "warn")
B("Hepatitis B *vaccine*? Doctor se poocho", "हेपेटाइटिस बी का टीका लगा है या नहीं, डॉक्टर से पूछो। ये लिवर को एक और खतरे से बचाता है।", "pill", "check")
B("Liver *maaf karta* hai, mauka do", "लिवर बहुत माफ करने वाला अंग है। उसे मौका दो, वो खुद को ठीक कर सकता है।", "liver", "good")
beats.append({"type": "comments", "show": "Tumhare ultrasound mein *kya grade* aaya?", "lines": ["Grade 1", "Grade 2 😬", "Kabhi karaya nahi"], "tts": "तुम्हारे अल्ट्रासाउंड में फैटी लिवर का कौन सा ग्रेड आया था? कमेंट में बताओ।", "m": "liver"})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो काम का लगा तो लाइक करो, शेयर करो, और ऐसी और वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day76_fatty_liver", "day": 76, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Jaanch aur ilaaj ke liye doctor se milein. Koi bhi supplement doctor ki salah se.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day76_fatty_liver.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
print(f"beats={len(beats)} words={sum(len(b['tts'].split()) for b in beats)} -> {out}")
