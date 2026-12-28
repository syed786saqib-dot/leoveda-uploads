#!/usr/bin/env python3
"""Day 70 long: Sugar/Diabetes ke 8 shuruaati signs."""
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

RED = {"color": "#d62839"}

# ---------- intro ----------
B("Sugar *chupchaap* aati hai", "शुगर, यानी डायबिटीज़, अक्सर चुपचाप आती है। सालों तक पता ही नहीं चलता।", "drop", "warn", tag="DIABETES", color="#ff5d73")
S(10, "India mein *10 crore+* logon ko diabetes", "एक बड़ी भारतीय स्टडी के हिसाब से भारत में दस करोड़ से ज़्यादा लोगों को डायबिटीज़ है।", suf=" crore+", m="cells", **RED)
S(13, "Aur *13 crore+* prediabetes mein", "और तेरह करोड़ से ज़्यादा लोग प्रीडायबिटीज़ में हैं, यानी खतरे की लाइन पर।", suf=" crore+", m="cells", **RED)
B("Kya hota hai? Khoon mein *sugar* jama", "डायबिटीज़ में खाने से आई शुगर सेल्स के अंदर ठीक से नहीं जा पाती, और खून में जमा होती रहती है।", "cells", "warn", color="#ffffff")
B("Chaabi: *insulin*", "शुगर को सेल्स के अंदर ले जाने वाली चाबी है इंसुलिन, जो पैंक्रियाज़ बनाता है।", "hormone", color="#3fb2ff")
B("Insulin kam, ya *kaam nahi karta*", "टाइप टू डायबिटीज़ में या तो इंसुलिन कम बनता है, या शरीर उस पर ठीक से रिस्पॉन्ड नहीं करता।", "hormone", "x", color="#3fb2ff")
B("Body *signal* deti hai, hum ignore karte hain", "लेकिन शरीर शुरू में ही कुछ सिग्नल देता है। हम उन्हें थकान या उम्र समझ कर टाल देते हैं।", "bust", "warn", organ="brain")
B("Aaj: *8 shuruaati signs* + kab test karayein", "आज देखेंगे आठ शुरुआती साइन, हर साइन के पीछे का साइंस, और कब टेस्ट कराना चाहिए। चलो शुरू करते हैं।", "drop", "good", color="#ff5d73")

# ---------- 1 peshaab ----------
CH(1, "Baar baar *peshaab*", "साइन नंबर एक: बार बार पेशाब आना।")
B("Raat ko *2-3 baar* uthna padta hai?", "क्या रात को दो तीन बार पेशाब के लिए उठना पड़ता है?", "bed", "night")
B("Khoon mein sugar zyada → *kidney* overtime", "जब खून में शुगर बहुत ज़्यादा होती है, तो किडनी उसे बाहर निकालने के लिए ओवरटाइम करती है।", "kidney", "warn")
B("Sugar ke saath *paani* bhi bahar", "शुगर अकेले बाहर नहीं जाती, अपने साथ पानी भी खींच कर ले जाती है। इसलिए पेशाब बार बार और ज़्यादा।", "drop", "warn")
B("Isliye body *paani kho* deti hai", "नतीजा: शरीर से पानी निकलता रहता है, और अगला साइन शुरू होता है।", "glass", "x", level=0.25)
B("Fark samjho: zyada paani piya ya *sugar*?", "अगर तुमने दिन में ज़्यादा पानी या चाय पी है, तो पेशाब ज़्यादा आना नॉर्मल है। फर्क तब है जब बिना वजह रोज़ ऐसा हो।", "glass")
B("Bujurgon mein: *prostate* bhi wajah", "बड़ी उम्र के मर्दों में बार बार पेशाब प्रोस्टेट की वजह से भी हो सकता है। इसलिए अंदाज़ा नहीं, जाँच ज़रूरी है।", "bust", "check", organ="kidney")
B("Dhyaan do: *naya* badlaav hai ya nahi", "ध्यान दो, अगर ये बदलाव नया है और हफ्तों से चल रहा है, तो इसे इग्नोर मत करो।", "clock")

# ---------- 2 pyaas ----------
CH(2, "Bahut zyada *pyaas*", "साइन नंबर दो: बहुत ज़्यादा प्यास।")
B("Paani piyo, phir bhi *gala sookha*", "पानी पीते रहो, फिर भी गला सूखा, मुँह सूखा।", "glass", "warn", level=0.3)
B("Dimaag ko signal: *paani chahiye*", "क्योंकि शरीर पेशाब में पानी खो रहा है, दिमाग लगातार प्यास का सिग्नल भेजता है।", "brain", "warn")
B("Galti: *cold drink, juice* se pyaas bujhana", "और सबसे बड़ी गलती? प्यास बुझाने के लिए कोल्ड ड्रिंक या पैकेट जूस पीना।", "sugar", "x")
B("Isse sugar *aur badhti* hai", "इससे खून में शुगर और बढ़ती है, और चक्कर और तेज़ हो जाता है।", "drop", "warn", color="#ff5d73")
B("Sardi mein bhi *pyaas*? Ye alag sign", "सर्दियों में भी अगर बहुत प्यास लगती है, तो ये आम बात नहीं है।", "drop", "warn")
B("Pyaas lage toh: *saada paani*", "प्यास लगे तो सादा पानी, और अगर प्यास असामान्य लगे तो शुगर चेक कराओ।", "glass", "good")

# ---------- 3 bhookh ----------
CH(3, "Khaane ke baad bhi *bhookh*", "साइन नंबर तीन: खाने के बाद भी भूख।")
B("Abhi khaaya, phir bhi *bhookh*?", "अभी खाना खाया, और थोड़ी देर में फिर भूख?", "plate", "warn")
B("Khoon mein sugar bharpoor, par *cells bhookhe*", "खून में शुगर भरपूर है, लेकिन इंसुलिन ठीक से काम न करे तो सेल्स तक ऊर्जा नहीं पहुँचती।", "cells", "x", color="#ffffff")
B("Cells chillaate hain: *aur khao*", "सेल्स भूखे रहते हैं और दिमाग को बार बार खाने का सिग्नल भेजते हैं।", "brain", "warn")
B("Khaas kar *meetha* khaane ka mann", "खास कर मीठा और मैदा खाने का मन बहुत करता है।", "sugar", "warn")
B("Meetha → sugar spike → *crash* → phir bhookh", "मीठा खाओ, शुगर तेज़ी से ऊपर जाती है, फिर तेज़ी से गिरती है, और फिर से भूख लगती है। ये एक चक्कर है।", "gauge", "warn", to=0.9)
B("Sabut anaaj, *dheere* pachne wala khaana", "मैदे की जगह साबुत अनाज, जो धीरे पचता है, और शुगर को धीरे धीरे बढ़ाता है।", "herb", "good", herb="seeds", color="#c9a23a")
B("Fix: har meal mein *protein + fiber*", "फिक्स: हर खाने में प्रोटीन और फाइबर, जैसे दाल, सब्ज़ी, सलाद, दही। ये भूख को शांत रखते हैं।", "plate", "good")

# ---------- 4 wazan ----------
CH(4, "Bina wajah *wazan kam*", "साइन नंबर चार: बिना वजह वज़न कम होना।")
B("Diet nahi, gym nahi, phir bhi *wazan gir raha*", "ना डाइट, ना जिम, फिर भी वज़न अपने आप गिर रहा है?", "scale", "warn")
B("Energy na mile toh body *charbi aur muscle* jalati hai", "जब सेल्स को शुगर से ऊर्जा नहीं मिलती, तो शरीर चर्बी और मसल्स तोड़ कर ऊर्जा बनाता है।", "fat", "warn")
B("Saath mein *paani* bhi nikal raha", "और पेशाब में पानी और कैलोरी भी निकल रही है।", "drop", "x")
B("Ye sign *serious* hai", "बिना वजह वज़न गिरना गंभीर साइन है। इसे अच्छी खबर मत समझो।", "scale", "warn", tag="DHYAAN DO")
B("Type 1 mein ye *tezi* se hota hai", "टाइप वन डायबिटीज़ में, जो अक्सर कम उम्र में होती है, ये वज़न बहुत तेज़ी से गिरता है।", "scale", "warn")
B("Turant *doctor* aur test", "अगर ऐसा हो रहा है, तो जल्दी डॉक्टर को दिखाओ और जाँच कराओ।", "bust", "check", organ="heart")

# ---------- 5 thakaan ----------
CH(5, "Hamesha *thakaan*", "साइन नंबर पाँच: हमेशा थकान।")
B("Subah utho, phir bhi *thake hue*", "सुबह उठते ही थकान, दोपहर में आँखें भारी।", "battery", "warn", **{"from": 0.8, "to": 0.15})
B("Fuel hai, par *engine tak nahi* pahunchta", "ईंधन टंकी में है, पर इंजन तक नहीं पहुँच रहा। यही हाल सेल्स का है।", "cells", color="#ffffff")
B("Paani ki kami bhi *thakaata* hai", "ऊपर से पानी की कमी भी थकान और सुस्ती बढ़ाती है।", "glass", "warn", level=0.3)
B("Khaane ke baad *neend*? Sugar spike-crash", "खाने के बाद बहुत नींद आना भी शुगर के ऊपर नीचे होने से जुड़ा हो सकता है।", "bed", "warn")
B("Chidchidapan, *dhyaan na lagna*", "शुगर ऊपर नीचे हो तो चिड़चिड़ापन और काम में ध्यान न लगना भी हो सकता है।", "brain", "warn")
B("Khaane ke baad walk: *thakaan kam*", "खाने के बाद दस मिनट टहलने से शुगर का स्पाइक कम होता है, और सुस्ती भी कम लगती है।", "clock", "good")
B("Thakaan ki kai wajah, *test* se pata chalega", "थकान की कई वजहें होती हैं, लेकिन लंबी थकान में शुगर टेस्ट ज़रूर शामिल करो।", "drop", "check", color="#ff5d73")

# ---------- 6 nazar ----------
CH(6, "*Dhundhli* nazar", "साइन नंबर छह: धुंधली नज़र।")
B("Kabhi saaf, kabhi *dhundhla*", "कभी साफ दिखता है, कभी धुंधला? चश्मे का नंबर बार बार बदल रहा है?", "eye", "warn")
B("Sugar badhe toh aankh ke *lens* mein paani", "शुगर ज़्यादा हो तो आँख के लेंस में पानी का संतुलन बदलता है, और फोकस बिगड़ता है।", "eye")
B("Lambe samay mein: *retina* ki naso par asar", "और लंबे समय तक बिना कंट्रोल की शुगर आँख के पर्दे, यानी रेटिना की नसों को नुकसान पहुँचा सकती है।", "eye", "x")
B("Shuru mein *dard nahi* hota", "शुरुआत में आँख में कोई दर्द नहीं होता। इसलिए नुकसान का पता देर से चलता है।", "eye", "warn")
B("Sugar control → nazar *wapas saaf*", "अच्छी बात: शुरुआती धुंधलापन अक्सर शुगर कंट्रोल होने पर ठीक हो जाता है।", "eye", "good")
B("Diabetes ho toh: *saal mein ek baar* aankh check", "डायबिटीज़ है तो साल में एक बार आँखों की जाँच ज़रूर कराओ।", "eye", "check")

# ---------- 7 ghav ----------
CH(7, "Ghav *der se* bharna", "साइन नंबर सात: घाव देर से भरना और बार बार इन्फेक्शन।")
B("Chhoti chot, par *hafton* tak", "छोटी सी चोट, और ठीक होने में हफ्तों लग रहे हैं?", "clock", "warn")
B("Zyada sugar → *khoon ka bahaav* aur immunity kamzor", "ज़्यादा शुगर खून के बहाव और इम्यूनिटी के सेल्स दोनों को कमज़ोर करती है।", "cells", "warn", **RED)
B("Bacteria aur fungus ko *sugar pasand*", "और बैक्टीरिया और फंगस को शुगर बहुत पसंद है।", "bacteria", "warn")
B("Baar baar: *skin, peshaab, fungal* infection", "इसलिए बार बार त्वचा, पेशाब या फंगल इन्फेक्शन होना भी एक साइन हो सकता है।", "bacteria", "x")
B("Masoodon se *khoon*, baar baar chhaale", "मसूड़ों से खून आना और मसूड़ों की बीमारी भी डायबिटीज़ में ज़्यादा होती है।", "bacteria", "warn")
B("Chot par *haldi-mitti* nahi, saaf safai", "घाव पर घरेलू लेप लगाने से पहले साफ पानी से धोओ, और ठीक न हो तो डॉक्टर को दिखाओ।", "drop", "check")
B("Pairon ka *khaas dhyaan*", "डायबिटीज़ वालों को पैरों का खास ध्यान रखना चाहिए। रोज़ पैर देखो, नंगे पैर मत चलो।", "bone", "check")

# ---------- 8 jhunjhunahat + gardan ----------
CH(8, "Jhunjhunahat aur *kaali gardan*", "साइन नंबर आठ: हाथ पैर में झुनझुनी, और गर्दन पर काले धब्बे।")
B("Haath-pair mein *jhunjhunahat*, sunnpan", "हाथ पैरों में झुनझुनी, सुई चुभने जैसा, या सुन्नपन?", "nerve", "warn")
B("Zyada sugar *naso* ko nuksaan deti hai", "लंबे समय तक ज़्यादा शुगर नसों को नुकसान पहुँचा सकती है। इसे न्यूरोपैथी कहते हैं।", "nerve", "x")
B("Gardan, bagal mein *kaale, mote* dhabbe", "और गर्दन के पीछे या बगल में काली, मोटी, मखमली त्वचा?", "bust", "warn")
B("Ye *insulin resistance* ka sign ho sakta hai", "इसे एकैंथोसिस निग्रिकेंस कहते हैं। ये अक्सर इंसुलिन रेज़िस्टेंस का संकेत होता है। इसे मैल समझ कर रगड़ो मत।", "hormone", "warn", color="#3fb2ff")
B("Pehle *pairon* mein, raat ko zyada", "ये झुनझुनी अक्सर पहले पैरों की उंगलियों में शुरू होती है, और रात को ज़्यादा महसूस होती है।", "nerve", "warn")
B("Pair sunn → chot ka *pata nahi* chalta", "पैर सुन्न हों तो चोट का पता नहीं चलता, और छोटा घाव बड़ा बन सकता है।", "bone", "x")
B("Pet ki charbi + ye dhabbe = *test karao*", "पेट पर चर्बी और ये धब्बे, दोनों हों तो जल्दी शुगर टेस्ट कराओ।", "waist", "check", big=True)

# ---------- plan ----------
CH(9, "Sugar ka plan: *aaj se*", "अब बात करते हैं प्लान की। पहले टेस्ट, फिर आदतें।", label="PLAN", of=9)
L("Kaunse *test*?", ["*Fasting sugar*: 100-125 = prediabetes, 126+ = diabetes", "*HbA1c*: 5.7-6.4% = prediabetes, 6.5%+ = diabetes", "Report hamesha *doctor* ko dikhao"], "कौन से टेस्ट? फास्टिंग शुगर: सौ से एक सौ पच्चीस प्रीडायबिटीज़, एक सौ छब्बीस या ज़्यादा डायबिटीज़। एचबीए वन सी: पाँच दशमलव सात से छह दशमलव चार प्रीडायबिटीज़, छह दशमलव पाँच या ज़्यादा डायबिटीज़। रिपोर्ट हमेशा डॉक्टर को दिखाओ।", "drop")
L("Kab test karayein?", ["Umar *30+* (Indians mein jaldi risk)", "Family mein diabetes", "Pet ki charbi, BP, kam activity"], "कब टेस्ट कराएं? तीस साल के बाद, परिवार में डायबिटीज़ हो, पेट की चर्बी हो, बीपी हो, या दिन भर बैठे रहते हो।", "clock")
S(58, "Prediabetes mein lifestyle se risk *58%* tak kam", "एक बड़ी अमेरिकी स्टडी में प्रीडायबिटीज़ वाले लोगों ने लाइफस्टाइल बदली, तो डायबिटीज़ का खतरा अट्ठावन प्रतिशत तक कम हुआ।", suf="%", m="battery", tag="RESEARCH", **{"from": 0.3, "to": 0.9})
L("Roz ka *plan*", ["Har khaane ke baad *10 min walk*", "Cold drink, mithai, maida *kam*", "Thali: *aadhi sabzi*, protein, thoda chawal-roti"], "रोज़ का प्लान: हर खाने के बाद दस मिनट टहलो। कोल्ड ड्रिंक, मिठाई, मैदा कम। थाली में आधी सब्ज़ी, एक हिस्सा प्रोटीन, और थोड़ा चावल रोटी।", "plate")
L("Aur *3 aadatein*", ["Wazan *5-7%* kam", "Roz *7 ghante* neend", "Hafte mein *150 min* exercise"], "और तीन आदतें: वज़न पाँच से सात प्रतिशत कम, रोज़ सात घंटे की नींद, और हफ्ते में डेढ़ सौ मिनट एक्सरसाइज़।", "dumbbell")
B("Ayurveda: *methi dana* par kuch research", "आयुर्वेद में मेथी दाना शुगर के लिए जाना जाता है, और इस पर कुछ रिसर्च भी है।", "herb", tag="AYURVEDA", herb="seeds", color="#c9a23a")
B("Lekin *dawai ki jagah* nahi, doctor ki salah se", "लेकिन ये दवाई की जगह नहीं है। कोई भी जड़ी बूटी डॉक्टर की सलाह से, और शुगर की दवाई खुद से कभी बंद मत करो।", "pill", "warn")
B("Bahut zyada sugar + ulti, behoshi = *emergency*", "अगर शुगर बहुत ज़्यादा हो और उल्टी, बहुत कमज़ोरी या बेहोशी जैसा लगे, तो तुरंत अस्पताल जाओ।", "heart", "warn", tag="EMERGENCY")
B("Ek sign = diabetes *nahi*, par test zaroor", "याद रखो, इनमें से एक साइन होने का मतलब डायबिटीज़ नहीं है। लेकिन दो तीन साइन हों, तो टेस्ट ज़रूर कराओ।", "drop", "check", color="#ff5d73")
B("Jaldi pakdo = *control aasaan*", "याद रखो, शुगर जितनी जल्दी पकड़ में आए, उतना कंट्रोल आसान।", "drop", "good", color="#3ddc84")
beats.append({"type": "comments", "show": "Tumne aakhri baar *sugar test* kab karaya?", "lines": ["Kabhi nahi...", "Pichhle saal", "Kal hi karaunga!"], "tts": "तुमने आखिरी बार शुगर टेस्ट कब कराया था? कमेंट में बताओ। और ये वीडियो अपने मम्मी पापा को ज़रूर भेजो।", "m": "drop", "p": {"color": "#ff5d73"}})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो काम का लगा तो लाइक करो, शेयर करो, और ऐसी और वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day70_diabetes_signs", "day": 70, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Jaanch aur ilaaj ke liye doctor se milein. Dawai khud se band na karein.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day70_diabetes_signs.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
print(f"beats={len(beats)} words={sum(len(b['tts'].split()) for b in beats)} -> {out}")
