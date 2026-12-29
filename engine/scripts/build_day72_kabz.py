#!/usr/bin/env python3
"""Day 72 long: Kabz (constipation) ki 8 wajah aur aasaan ilaaj."""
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
B("Subah *pet saaf* nahi hota?", "सुबह पेट साफ नहीं होता? टॉयलेट में दस दस मिनट बैठना पड़ता है?", "intestine", "warn", tag="KABZ")
S(22, "India mein lagbhag *22%* log kabz se pareshaan", "एक भारतीय सर्वे के हिसाब से लगभग बाईस प्रतिशत लोग कब्ज़ से परेशान हैं।", suf="%", m="intestine", tag="SURVEY")
B("Kabz matlab kya? *Hafte mein 3 baar se kam*", "कब्ज़ का मतलब: हफ्ते में तीन बार से कम पेट साफ होना, या सख्त मल, या ज़ोर लगाना पड़ना।", "clock")
B("Khaana pet se *aant* tak ka safar", "खाना पेट से होकर छोटी आंत, फिर बड़ी आंत तक जाता है।", "stomach")
B("Badi aant *paani sokhti* hai", "बड़ी आंत मल में से पानी सोखती है। मल जितना ज़्यादा देर रुकेगा, उतना सूखा और सख्त होगा।", "intestine", "warn")
B("Aant ki *lehrein* mal ko aage dhakelti hain", "आंत की दीवारें लहरों की तरह सिकुड़ती हैं और मल को आगे धकेलती हैं। ये लहरें धीमी हों, तो कब्ज़।", "intestine")
B("Kabz ko *chhoti baat* mat samjho", "लंबी कब्ज़ से बवासीर, फिशर, पेट फूलना और चिड़चिड़ापन हो सकता है।", "bust", "warn", organ="intestine")
B("Aaj: *8 wajah* + aasaan ilaaj", "आज देखेंगे कब्ज़ की आठ असली वजह, हर वजह का साइंस, और आसान घरेलू प्लान। चलो शुरू करते हैं।", "intestine", "good")

# ---------- 1 fiber ----------
CH(1, "Khaane mein *fiber kam*", "वजह नंबर एक: खाने में फाइबर कम।", label="WAJAH")
B("Maida, bread, biscuit, *fast food*", "मैदा, ब्रेड, बिस्किट, पिज़्ज़ा, ये सब फाइबर में बहुत कम हैं।", "plate", "x")
B("Fiber = mal ka *volume* aur naram-pan", "फाइबर मल का वज़न बढ़ाता है और उसमें पानी पकड़ कर रखता है, जिससे मल नरम रहता है।", "herb", "good", herb="seeds", color="#c9a23a")
B("Fiber = aant ke *achchhe bacteria* ka khaana", "और फाइबर आंत के अच्छे बैक्टीरिया का खाना है।", "bacteria", "good", color="#3ddc84")
S(25, "Roz chahiye lagbhag *25-30 gram* fiber", "बड़ों को रोज़ लगभग पच्चीस से तीस ग्राम फाइबर चाहिए। ज़्यादातर लोग इसका आधा भी नहीं खाते।", suf="+ g", m="plate")
B("Fiber kahan? *Dal, sabzi, phal, saabut anaaj*", "फाइबर कहाँ से? दाल, हरी सब्ज़ी, फल, चोकर वाला आटा, ओट्स, दलिया।", "herb", "good", herb="leaf")
B("Do tarah ka fiber: *ghulne wala*, na ghulne wala", "फाइबर दो तरह का होता है। घुलने वाला, जो जेल बनाता है, जैसे ओट्स और इसबगोल। और न घुलने वाला, जो मल को आगे धकेलता है, जैसे चोकर और सब्ज़ियाँ।", "herb", herb="seeds", color="#c9a23a")
B("Chhilke wale phal: *seb, amrood* chhilke samet", "सेब, अमरूद, नाशपाती छिलके समेत खाओ। छिलके में ही ज़्यादा फाइबर होता है।", "herb", "good", herb="leaf")
B("Dheere badhao, warna *gas*", "फाइबर एकदम से मत बढ़ाओ, धीरे धीरे बढ़ाओ, वरना गैस और पेट फूलना हो सकता है।", "stomach", "warn")

# ---------- 2 paani ----------
CH(2, "*Paani* kam peena", "वजह नंबर दो: पानी कम पीना।", label="WAJAH")
B("Paani kam → aant *aur paani* kheenchti hai", "जब शरीर में पानी कम हो, तो बड़ी आंत मल से और ज़्यादा पानी खींच लेती है।", "drop", "warn")
B("Nateeja: *sakht, sookha* mal", "नतीजा: मल सख्त और सूखा, और निकालने में ज़ोर लगाना पड़ता है।", "intestine", "x")
B("Fiber badhao toh *paani bhi* badhao", "और ध्यान दो, फाइबर बढ़ाओ तो पानी भी बढ़ाओ। बिना पानी के फाइबर उल्टा कब्ज़ कर सकता है।", "glass", "warn", level=0.4)
B("Chai-coffee *paani ki jagah* nahi", "चाय कॉफी को पानी की गिनती में मत डालो।", "chai", "x")
B("Sardi mein *pyaas kam*, kabz zyada", "सर्दियों में प्यास कम लगती है, पानी कम पीते हैं, और कब्ज़ बढ़ जाती है।", "glass", "warn", level=0.3)
B("Peshaab *halka peela* = paani theek", "आसान टेस्ट: पेशाब हल्का पीला है, तो पानी लगभग ठीक है।", "glass", "check", level=0.8)

# ---------- 3 baithe rehna ----------
CH(3, "Din bhar *baithe* rehna", "वजह नंबर तीन: दिन भर बैठे रहना।", label="WAJAH")
B("Office, phone, sofa: *8-10 ghante* baithe", "ऑफिस की कुर्सी, फोन, सोफा, दिन में आठ दस घंटे बैठे रहना।", "phone", "warn")
B("Body hile toh *aant bhi hilti* hai", "जब शरीर हिलता है, तो आंतों की लहरें भी तेज़ होती हैं।", "intestine", "good")
B("Kam chalna = *sust aant*", "कम चलना फिरना, यानी सुस्त आंत।", "intestine", "x")
B("Fix: roz *30 minute* walk", "फिक्स: रोज़ तीस मिनट तेज़ चलो। और हर घंटे उठ कर दो तीन मिनट टहलो।", "clock", "good")
B("Yoga: *pawanmuktasana*, malasana", "योग में पवनमुक्तासन और मलासन पेट के लिए अच्छे माने जाते हैं। कुछ मिनट रोज़ करो।", "joint", "good")
B("Khaane ke baad *10 min* tehlo", "खाने के बाद दस मिनट टहलना पाचन के लिए भी अच्छा है।", "clock", "check")

# ---------- 4 pressure rokna ----------
CH(4, "*Pressure rokna*", "वजह नंबर चार: पेट का प्रेशर रोकना।", label="WAJAH")
B("Office mein, safar mein: *baad mein jaunga*", "ऑफिस में, सफर में, बाहर के टॉयलेट से बचने के लिए, बाद में जाऊँगा।", "clock", "warn")
B("Roko toh mal *wapas upar* aur sookhta", "प्रेशर रोकने से मल आंत में और देर रुकता है, और पानी सूखता जाता है।", "intestine", "x")
B("Baar baar roko → signal *kamzor*", "बार बार रोकने से शरीर का सिग्नल भी कमज़ोर हो जाता है।", "nerve", "warn")
B("Fix: *roz ek hi time*", "फिक्स: रोज़ एक ही समय पर, खासकर सुबह नाश्ते के बाद, टॉयलेट जाने की आदत डालो।", "clock", "good")
B("Ise *gastrocolic reflex* kehte hain", "इसे गैस्ट्रोकोलिक रिफ्लेक्स कहते हैं। पेट में खाना जाते ही बड़ी आंत को आगे बढ़ने का सिग्नल मिलता है।", "stomach", "good")
B("5-10 minute baitho, *zabardasti* nahi", "पाँच दस मिनट बैठो। ना हो तो ज़बरदस्ती ज़ोर मत लगाओ, बाद में फिर कोशिश करो।", "clock", "check")
B("Nashte ke baad aant *sabse active*", "खाने के बाद आंतें अपने आप ज़्यादा एक्टिव होती हैं। इसका फायदा उठाओ।", "intestine", "good")

# ---------- 5 neend / routine ----------
CH(5, "Bigdi *neend aur routine*", "वजह नंबर पाँच: बिगड़ी नींद और रूटीन।", label="WAJAH")
B("Raat ko late, *subah jaldi* bhaagna", "रात को देर से सोना, सुबह जल्दी भागना, टॉयलेट के लिए टाइम ही नहीं।", "bed", "night")
B("Aant ki bhi *body clock* hoti hai", "आंतों की भी अपनी घड़ी होती है। रोज़ समय बदलेगा, तो आंत भी कंफ्यूज़।", "clock", "warn")
B("Safar mein kabz? *Yahi wajah*", "इसीलिए सफर में कई लोगों को कब्ज़ हो जाता है।", "clock")
B("Raat ka *heavy, late* dinner bhi wajah", "रात को देर से और भारी खाना भी पाचन धीमा करता है।", "plate", "x")
B("Dinner sone se *2-3 ghante* pehle", "डिनर सोने से दो तीन घंटे पहले, और हल्का।", "clock", "good")
B("Fix: sone, khaane ka *fixed time*", "फिक्स: सोने, उठने और खाने का समय फिक्स रखो।", "bed", "good")

# ---------- 6 dawaiyan ----------
CH(6, "Kuch *dawaiyan*", "वजह नंबर छह: कुछ दवाइयाँ।", label="WAJAH")
B("Kuch dawaiyon ka side effect: *kabz*", "कुछ दवाइयों का साइड इफेक्ट कब्ज़ होता है।", "pill", "warn")
B("Jaise *iron*, kuch dard ki dawai, kuch antacid", "जैसे आयरन की गोली, कुछ दर्द की तेज़ दवाइयाँ, कुछ एसिडिटी की दवाइयाँ, और कुछ बीपी की दवाइयाँ।", "pill", "warn")
B("Dawai *khud se band* mat karo", "लेकिन दवाई खुद से बंद मत करो। डॉक्टर को बताओ, वो विकल्प दे सकते हैं।", "pill", "check")
B("Iron le rahe ho? *Fiber aur paani* badhao", "अगर आयरन की गोली ले रहे हो, तो फाइबर और पानी ज़रूर बढ़ाओ, और डॉक्टर को बताओ।", "drop", "check")
B("Laxative ki *aadat* mat daalo", "और रोज़ खुद से जुलाब की गोली लेने की आदत मत डालो। डॉक्टर की सलाह से ही।", "pill", "x", tag="DHYAAN DO")

# ---------- 7 stress ----------
CH(7, "*Stress* aur jaldbaazi", "वजह नंबर सात: स्ट्रेस और जल्दबाज़ी।", label="WAJAH")
B("Pet aur dimaag *jude* hue hain", "पेट और दिमाग नसों से जुड़े हुए हैं। इसे गट ब्रेन कनेक्शन कहते हैं।", "brain", tag="GUT-BRAIN")
B("Tension → aant ki lehrein *gadbad*", "टेंशन में आंतों की लहरें गड़बड़ हो जाती हैं। किसी को कब्ज़, किसी को दस्त।", "nerve", "warn")
B("Toilet mein *phone*? Galti", "और टॉयलेट में फोन ले कर बैठना? इससे ध्यान भटकता है, और देर तक ज़ोर लगाने की आदत पड़ती है।", "phone", "x")
B("Zor lagana → *bawaseer, fissure* ka khatra", "ज़्यादा ज़ोर लगाने से बवासीर और फिशर का खतरा बढ़ता है। इसमें खून या दर्द हो सकता है।", "drop", "warn", color="#d62839")
B("Roz *10 minute* shaanti: walk, saans, dhyaan", "रोज़ दस मिनट शांति: टहलना, गहरी साँस, या ध्यान। ये पेट को भी आराम देता है।", "brain", "good")
B("Fix: *gehri saans*, aaraam se", "फिक्स: टॉयलेट में आराम से बैठो, गहरी साँस लो, ज़ोर मत लगाओ।", "lungs", "good")

# ---------- 8 posture + bimari ----------
CH(8, "Galat *posture* aur chhupi bimari", "वजह नंबर आठ: गलत पोस्चर, और कभी कभी कोई छुपी बीमारी।", label="WAJAH")
B("Western toilet mein *aant mudi* rehti hai", "सीधा बैठने पर आंत का आखिरी हिस्सा थोड़ा मुड़ा रहता है, जिससे मल निकलने में दिक्कत।", "bone", "warn")
B("Fix: pairon ke neeche *chhota stool*", "फिक्स: पैरों के नीचे छोटा स्टूल रखो, घुटने थोड़े ऊपर। इंडियन पोज़िशन जैसा।", "bone", "good")
B("Thyroid kam, *sugar*, kam activity", "थायरॉइड कम होना, डायबिटीज़, और कुछ और बीमारियाँ भी कब्ज़ कर सकती हैं।", "hormone", "warn", color="#3fb2ff")
B("*Dahi, chaach*: achchhe bacteria", "दही और छाछ में अच्छे बैक्टीरिया होते हैं, जो कई लोगों में पाचन में मदद करते हैं।", "bacteria", "good", color="#3ddc84")
B("Thyroid ka *test* sasta aur aasaan", "लंबी कब्ज़ के साथ थकान और वज़न बढ़ना हो, तो थायरॉइड टेस्ट करवाना आसान है।", "hormone", "check", color="#3fb2ff")
B("Mal mein *khoon*, wazan girna = turant doctor", "अगर मल में खून आए, बिना वजह वज़न गिरे, या पचास के बाद अचानक आदत बदले, तो तुरंत डॉक्टर को दिखाओ।", "drop", "warn", tag="RED FLAG", color="#d62839")

# ---------- plan ----------
CH(9, "Kabz ka *plan*: aaj se", "अब बात करते हैं प्लान की।", label="PLAN", of=9)
L("Subah ka *routine*", ["Uthte hi *1-2 glass* gunguna paani", "*Nashte* ke baad toilet ka fixed time", "Pairon ke neeche *stool*"], "सुबह का रूटीन: उठते ही एक दो गिलास गुनगुना पानी, नाश्ते के बाद टॉयलेट का फिक्स टाइम, और पैरों के नीचे स्टूल।", "glass")
L("Thali mein *fiber*", ["*Dal, sabzi, salad* har meal mein", "Roz *2 phal*: papita, amrood, nashpati", "Atta *chokar wala*, maida kam"], "थाली में फाइबर: हर खाने में दाल, सब्ज़ी, सलाद। रोज़ दो फल, जैसे पपीता, अमरूद, नाशपाती। आटा चोकर वाला, मैदा कम।", "plate")
B("*Bhige hue anjeer* ya kishmish", "रात को दो तीन अंजीर या थोड़ी किशमिश भिगो दो, सुबह खाओ।", "herb", "good", herb="seeds", color="#8b5a2b")
S(8, "Roz *8-10 glass* paani", "रोज़ आठ से दस गिलास पानी। गर्मी में और ज़्यादा।", suf=" glass", m="glass")
L("Aur *3 aadatein*", ["Roz *30 min* walk", "*7 ghante* neend, fixed time", "Toilet mein *phone nahi*"], "और तीन आदतें: रोज़ तीस मिनट वॉक, सात घंटे की नींद फिक्स टाइम पर, और टॉयलेट में फोन नहीं।", "dumbbell")
B("Ayurveda: *isabgol* aur *triphala*", "आयुर्वेद में इसबगोल की भूसी और त्रिफला कब्ज़ के लिए जाने जाते हैं। इसबगोल पर अच्छी रिसर्च भी है।", "herb", tag="AYURVEDA", herb="powder", color="#c9a23a")
B("Isabgol ke saath *khoob paani*", "इसबगोल हमेशा पूरे गिलास पानी के साथ लो, वरना उल्टा अटक सकता है।", "glass", "warn", level=0.9)
B("Koi bhi churan *doctor ki salah* se", "कोई भी चूरन या जड़ी बूटी लंबे समय तक लेनी हो, तो डॉक्टर की सलाह से। प्रेग्नेंसी में भी पूछ कर।", "pill", "warn")
B("Bachchon aur bujurgon mein *jaldi* dikhao", "बच्चों और बुज़ुर्गों में कब्ज़ लंबी चले, तो जल्दी डॉक्टर को दिखाओ।", "bust", "check", organ="intestine")
B("Badlaav dikhne mein *1-2 hafte*", "ये बदलाव दिखने में एक दो हफ्ते लगते हैं। धैर्य रखो, और रोज़ करो।", "clock")
B("Pet saaf = *din saaf*", "याद रखो, आंत खुश, तो तुम खुश।", "intestine", "good")
beats.append({"type": "comments", "show": "Tumhare liye *kya kaam* karta hai?", "lines": ["Garam paani 💧", "Papita 🍈", "Isabgol!"], "tts": "तुम्हारे लिए कब्ज़ में क्या काम करता है? कमेंट में बताओ, दूसरों की भी मदद होगी।", "m": "intestine"})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो काम का लगा तो लाइक करो, शेयर करो, और ऐसी और वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day72_kabz", "day": 72, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Lambi kabz ya mal mein khoon ho toh doctor se milein.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day72_kabz.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
print(f"beats={len(beats)} words={sum(len(b['tts'].split()) for b in beats)} -> {out}")
