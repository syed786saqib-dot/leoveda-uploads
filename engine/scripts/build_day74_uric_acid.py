#!/usr/bin/env python3
"""Day 74 long: Uric acid badhne ki 8 wajah."""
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
B("Pair ke angoothe mein *raat ko tez dard*?", "रात को अचानक पैर के अंगूठे में तेज़ दर्द, सूजन, लाली? ये यूरिक एसिड हो सकता है।", "joint", "warn", tag="URIC ACID")
B("Uric acid kya hai? *Purine* ka kachra", "यूरिक एसिड शरीर का कचरा है। ये प्यूरिन नाम की चीज़ टूटने से बनता है, जो हमारे सेल्स और कुछ खानों में होती है।", "cells", color="#e8a317")
B("Normally *kidney* ise peshaab se nikalti hai", "आम तौर पर किडनी इसे पेशाब के रास्ते बाहर निकाल देती है।", "kidney", "good")
S(7, "Mardon mein lagbhag *7 mg/dL* se upar = high", "मर्दों में लगभग सात मिलीग्राम प्रति डेसीलीटर से ऊपर को आम तौर पर हाई माना जाता है। औरतों में थोड़ा कम।", suf=" mg/dL", m="drop", tag="LAB", color="#e8a317")
B("Zyada ho toh *sui jaise crystal*", "जब ये ज़्यादा हो जाता है, तो जोड़ों में सुई जैसे क्रिस्टल बनने लगते हैं।", "joint", "x")
B("Isse hota hai *gout* ka attack", "इसे गाउट कहते हैं। सबसे ज़्यादा पैर का अंगूठा, फिर टखना, घुटना।", "bone", "warn")
B("Aur kidney mein *pathri*", "और यही यूरिक एसिड किडनी में पथरी भी बना सकता है।", "kidney", "warn")
B("Aksar *bina lakshan* badhta hai", "ज़्यादातर लोगों में ये सालों तक बिना किसी लक्षण के बढ़ता रहता है।", "clock")
B("Mardon mein *zyada*, auraton mein menopause ke baad", "ये मर्दों में ज़्यादा होता है। औरतों में अक्सर मेनोपॉज़ के बाद बढ़ता है, क्योंकि उससे पहले हार्मोन थोड़ी सुरक्षा देते हैं।", "hormone", color="#3fb2ff")
B("Aaj: *8 wajah* + aasaan plan", "आज देखेंगे यूरिक एसिड बढ़ने की आठ असली वजह, और इसे कंट्रोल करने का आसान प्लान। चलो शुरू करते हैं।", "joint", "good")

# ---------- 1 meat ----------
CH(1, "*Red meat* aur organ meat", "वजह नंबर एक: रेड मीट और कलेजी जैसा ऑर्गन मीट।", label="WAJAH")
B("Mutton, *kaleji, gurda*: purine se bhare", "मटन, कलेजी, गुर्दा, भेजा, इनमें प्यूरिन बहुत ज़्यादा होता है।", "plate", "warn")
B("Kuch *seafood* bhi: jhinga, sardine", "कुछ सी फूड भी, जैसे झींगा, सार्डीन, और कुछ मछलियाँ।", "plate", "warn")
B("Zyada purine → *zyada uric acid*", "जितना ज़्यादा प्यूरिन, उतना ज़्यादा यूरिक एसिड बनेगा।", "cells", "x", color="#e8a317")
B("Dal aur sabzi? *Ghabrao mat*", "और दाल, पालक, मशरूम? घबराओ मत। रिसर्च में पौधों वाले प्यूरिन का खतरा मीट से काफी कम दिखा है।", "herb", "good", herb="seeds", color="#c9a23a")
B("*Yeast* aur gravy cube bhi purine wale", "खमीर वाली चीज़ें और कुछ बाज़ार के ग्रेवी क्यूब में भी प्यूरिन ज़्यादा होता है।", "plate", "warn")
B("Protein chahiye? *Doodh, dahi, paneer, dal*", "प्रोटीन चाहिए तो दूध, दही, पनीर, अंडा और दाल अच्छे विकल्प हैं।", "plate", "good")
B("Fix: meat *kam*, hafte mein 1-2 baar", "फिक्स: रेड मीट और कलेजी कम करो। खाओ तो हफ्ते में एक दो बार, थोड़ा।", "plate", "check")

# ---------- 2 sharab ----------
CH(2, "*Sharab*, khaas kar beer", "वजह नंबर दो: शराब, खास कर बियर।", label="WAJAH")
B("Beer mein khud *purine* hota hai", "बियर में खुद प्यूरिन होता है।", "glass", "warn", color="#e8a317", level=0.8)
B("Sharab kidney ko uric acid *nikalne se rokti* hai", "और शराब किडनी को यूरिक एसिड बाहर निकालने से रोकती है। डबल नुकसान।", "kidney", "x")
B("Party ke *agle din* attack? Yahi wajah", "इसीलिए कई लोगों को पार्टी के अगले दिन गाउट का अटैक आता है।", "joint", "warn")
B("Sharab se *paani ki kami* bhi", "और शराब शरीर में पानी की कमी करती है, जिससे यूरिक एसिड और गाढ़ा होता है।", "drop", "warn")
B("Fix: sharab *band ya bahut kam*", "फिक्स: शराब बंद, या बहुत कम। गाउट है तो बियर से खास दूरी।", "glass", "check", color="#7cc8ff", level=0.8)

# ---------- 3 meetha ----------
CH(3, "*Cold drink* aur meethe juice", "वजह नंबर तीन: कोल्ड ड्रिंक और मीठे पैकेट जूस।", label="WAJAH")
B("Inme *fructose* wali cheeni", "इनमें फ्रुक्टोज़ वाली चीनी होती है।", "sugar", "warn")
B("Fructose liver mein *uric acid banata* hai", "फ्रुक्टोज़ लिवर में टूटते समय सीधे यूरिक एसिड बनाता है।", "liver", "x")
B("Roz ek cold drink = *khatra badhta*", "बड़ी स्टडी में रोज़ मीठी ड्रिंक पीने वालों में गाउट का खतरा ज़्यादा मिला।", "sugar", "warn", tag="RESEARCH")
B("Shahad, *corn syrup* wali cheezein bhi", "शहद और कॉर्न सिरप वाली मीठी चीज़ों में भी फ्रुक्टोज़ होता है। ये भी कम।", "sugar", "x")
B("Chai mein bhi cheeni *kam* karo", "और चाय में चीनी भी धीरे धीरे कम करो।", "chai", "check")
B("Saabut phal *theek*, juice nahi", "पूरे फल ठीक हैं, उनमें फाइबर है। लेकिन पैकेट जूस और कोल्ड ड्रिंक नहीं।", "herb", "good", herb="leaf")

# ---------- 4 paani ----------
CH(4, "*Paani* kam peena", "वजह नंबर चार: पानी कम पीना।", label="WAJAH")
B("Paani kam → peshaab kam → uric acid *andar*", "पानी कम, तो पेशाब कम, और यूरिक एसिड शरीर के अंदर ही रुका रहता है।", "drop", "warn")
B("Gaadha khoon = *crystal* jaldi", "और खून में यूरिक एसिड गाढ़ा हो, तो क्रिस्टल जल्दी बनते हैं।", "joint", "x")
B("Pathri ka khatra bhi *badhta*", "किडनी में पथरी का खतरा भी बढ़ता है।", "kidney", "warn")
B("Garmi, gym, paseena: *aur paani*", "गर्मी में, जिम के बाद, या ज़्यादा पसीने में और पानी पियो।", "drop", "good")
B("Nimbu paani: *vitamin C* bhi", "बिना चीनी का नींबू पानी भी अच्छा है। कुछ रिसर्च में विटामिन सी यूरिक एसिड थोड़ा कम करता दिखा है।", "glass", "good", color="#f2e14c", level=0.8)
B("Fix: *8-10 glass*, peshaab halka peela", "फिक्स: दिन में आठ दस गिलास पानी। पेशाब हल्का पीला रहे। किडनी या दिल की बीमारी हो तो डॉक्टर से पूछो।", "glass", "check", level=0.9)

# ---------- 5 wazan ----------
CH(5, "Zyada *wazan*, pet ki charbi", "वजह नंबर पाँच: ज़्यादा वज़न और पेट की चर्बी।", label="WAJAH")
B("Charbi zyada → *uric acid zyada* banta", "ज़्यादा चर्बी वाले शरीर में यूरिक एसिड ज़्यादा बनता है।", "fat", "warn")
B("Insulin resistance → kidney *kam nikalti*", "और इंसुलिन रेज़िस्टेंस में किडनी यूरिक एसिड कम बाहर निकालती है।", "hormone", "x", color="#3fb2ff")
B("Uric acid, BP, sugar: *ek hi parivaar*", "इसीलिए यूरिक एसिड, बीपी, शुगर, और पेट की चर्बी अक्सर साथ साथ आते हैं।", "waist", "warn", big=True)
B("Kamar *badi* = risk bada", "कमर का साइज़ बढ़ना एक बड़ा संकेत है। मर्दों में नब्बे सेंटीमीटर से ज़्यादा पर ध्यान दो।", "waist", "warn")
B("Fix: wazan *dheere* kam karo", "फिक्स: वज़न धीरे धीरे कम करो। महीने में दो तीन किलो काफी है।", "scale", "good")

# ---------- 6 crash diet ----------
CH(6, "*Crash diet* aur bhookha rehna", "वजह नंबर छह: क्रैश डाइट और लंबा भूखा रहना।", label="WAJAH")
B("Ek dum bhookha → body *khud ko todti* hai", "एकदम भूखे रहने से शरीर अपने ही टिशू तोड़ता है, और प्यूरिन निकलता है।", "cells", "warn", color="#e8a317")
B("Saath mein *ketones* uric acid rokte", "साथ में भूख से बनने वाले कीटोन्स किडनी को यूरिक एसिड निकालने से रोकते हैं।", "kidney", "x")
B("Isliye *tez diet* mein attack", "इसीलिए बहुत तेज़ डाइटिंग के दौरान गाउट का अटैक आ सकता है।", "joint", "warn")
B("Lamba *upvaas*? Paani zaroor", "लंबा उपवास रखते हो, तो पानी ज़रूर पियो, और गाउट हो तो डॉक्टर से पूछो।", "glass", "check", level=0.8)
B("Bahut zyada *protein powder* bhi nahi", "और बहुत ज़्यादा प्रोटीन पाउडर या हाई प्रोटीन डाइट भी डॉक्टर की सलाह से।", "pill", "warn")
B("Fix: *santulit* khaana, dheere badlaav", "फिक्स: संतुलित खाना, और धीरे धीरे बदलाव।", "plate", "good")

# ---------- 7 dawai / kidney ----------
CH(7, "Kuch *dawaiyan* aur kamzor kidney", "वजह नंबर सात: कुछ दवाइयाँ और कमज़ोर किडनी।", label="WAJAH")
B("Peshaab badhane wali *BP ki dawai*", "बीपी में दी जाने वाली कुछ पेशाब बढ़ाने वाली दवाइयाँ यूरिक एसिड बढ़ा सकती हैं।", "pill", "warn")
B("Kuch aur dawaiyan bhi *asar* karti hain", "कुछ और दवाइयाँ भी असर करती हैं।", "pill")
B("Dawai *khud se band* mat karo", "लेकिन दवाई खुद से बंद मत करो। डॉक्टर को बताओ, वो बदल सकते हैं।", "pill", "check", tag="DHYAAN DO")
B("Low-dose aspirin? *Khud se mat chhodo*", "दिल के लिए कम डोज़ वाली एस्पिरिन भी थोड़ा असर कर सकती है, लेकिन इसे खुद से कभी मत छोड़ो।", "heart", "warn")
B("Kidney kamzor → *nikaas kam*", "और किडनी कमज़ोर हो, तो यूरिक एसिड ठीक से बाहर नहीं निकलता। इसलिए किडनी टेस्ट भी ज़रूरी।", "kidney", "warn")

# ---------- 8 genes + baithe ----------
CH(8, "*Genes* aur baithe rehna", "वजह नंबर आठ: खानदानी असर, और दिन भर बैठे रहना।", label="WAJAH")
B("Family mein gout? *Tumhara risk* zyada", "परिवार में किसी को गाउट है, तो तुम्हारा खतरा भी ज़्यादा है।", "bust", "warn", organ="kidney")
B("Kuch logon ki kidney *genes se* kam nikalti", "कुछ लोगों की किडनी जीन्स की वजह से ही यूरिक एसिड कम निकालती है।", "kidney")
B("Kam activity → *wazan aur insulin* bigde", "कम चलना फिरना वज़न और इंसुलिन दोनों बिगाड़ता है।", "clock", "x")
B("Hafte mein *150 minute* exercise", "हफ्ते में डेढ़ सौ मिनट एक्सरसाइज़, जैसे तेज़ चलना, साइकिल, तैराकी।", "dumbbell", "good")
B("Attack ke time *tez exercise* nahi", "लेकिन गाउट के अटैक के समय उस जोड़ पर ज़ोर मत डालो।", "joint", "warn")
B("Genes nahi badal sakte, *aadatein* badal sakte ho", "जीन्स नहीं बदल सकते, लेकिन आदतें बदल सकते हो।", "dumbbell", "good")

# ---------- plan ----------
CH(9, "Uric acid ka *plan*", "अब बात करते हैं प्लान की।", label="PLAN", of=9)
L("Pehle *test*", ["*Serum uric acid* blood test", "Saath mein *kidney*, sugar, lipid", "Report *doctor* ko dikhao"], "पहले टेस्ट: सीरम यूरिक एसिड का ब्लड टेस्ट, साथ में किडनी, शुगर, और कोलेस्ट्रॉल। रिपोर्ट डॉक्टर को दिखाओ।", "drop")
L("Kya *kam* karo", ["Red meat, *kaleji*, kuch seafood", "*Beer*, sharab", "Cold drink, *packet juice*"], "क्या कम करो: रेड मीट, कलेजी, कुछ सी फूड, बियर और शराब, कोल्ड ड्रिंक और पैकेट जूस।", "plate")
L("Kya *badhao*", ["*Paani* 8-10 glass", "Sabzi, dal, *saabut anaaj*", "Low-fat *doodh, dahi*"], "क्या बढ़ाओ: पानी आठ दस गिलास, सब्ज़ी, दाल, साबुत अनाज, और कम फैट वाला दूध दही, जो रिसर्च में फायदेमंद दिखे हैं।", "glass")
L("Aur *3 aadatein*", ["Roz *30 min* walk", "Wazan *dheere* kam", "Bhookha mat raho, *crash diet* nahi"], "और तीन आदतें: रोज़ तीस मिनट वॉक, वज़न धीरे धीरे कम, और क्रैश डाइट नहीं।", "dumbbell")
B("Ayurveda: *giloy, punarnava* ka zikr", "आयुर्वेद में गिलोय और पुनर्नवा का ज़िक्र मिलता है, लेकिन इन पर रिसर्च अभी कम है। डॉक्टर की सलाह से ही लो।", "herb", tag="AYURVEDA", herb="roots", color="#8b5a2b")
B("Attack aaye toh: *aaraam, barf*, doctor", "गाउट का अटैक आए तो जोड़ को आराम दो, कपड़े में लपेट कर बर्फ लगाओ, और डॉक्टर को दिखाओ।", "joint", "check")
B("Uric acid ki dawai: *sirf doctor* se", "यूरिक एसिड कम करने की दवाई सिर्फ डॉक्टर की सलाह से, और खुद से बंद मत करो।", "pill", "warn")
B("Jod laal, garam + *bukhaar* = turant doctor", "अगर जोड़ बहुत लाल, गरम हो, और साथ में बुखार हो, तो ये इन्फेक्शन हो सकता है। तुरंत डॉक्टर के पास जाओ।", "joint", "warn", tag="RED FLAG")
B("High hai par dard nahi? *Phir bhi* dhyaan", "यूरिक एसिड हाई है पर दर्द नहीं? फिर भी आदतें सुधारो, और डॉक्टर से पूछो कि दवाई की ज़रूरत है या नहीं।", "drop", "check", color="#e8a317")
B("Control mein = *jod aur kidney* safe", "यूरिक एसिड कंट्रोल में, तो जोड़ और किडनी दोनों सुरक्षित।", "kidney", "good")
beats.append({"type": "comments", "show": "Tumhara *uric acid* kitna aaya tha?", "lines": ["Kabhi check nahi kiya", "7 se upar 😬", "Normal hai!"], "tts": "तुम्हारा यूरिक एसिड आखिरी बार कितना आया था? कमेंट में बताओ।", "m": "drop", "p": {"color": "#e8a317"}})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो काम का लगा तो लाइक करो, शेयर करो, और ऐसी और वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day74_uric_acid", "day": 74, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Jaanch aur ilaaj ke liye doctor se milein. Dawai khud se band na karein.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day74_uric_acid.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
print(f"beats={len(beats)} words={sum(len(b['tts'].split()) for b in beats)} -> {out}")
