#!/usr/bin/env python3
"""Day 80 long: High cholesterol ki 8 asli wajah."""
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
B("Report mein *cholesterol high*? Par koi dard nahi", "रिपोर्ट में कोलेस्ट्रॉल हाई आया? पर कोई दर्द नहीं, कोई लक्षण नहीं?", "heart", "warn", tag="CHOLESTEROL")
B("Yahi toh *khatra* hai: chup-chaap", "यही तो खतरा है। हाई कोलेस्ट्रॉल चुपचाप सालों तक नसों में जमता रहता है।", "heart", "x")
B("Cholesterol *dushman nahi*", "पर पहले समझो: कोलेस्ट्रॉल दुश्मन नहीं है। शरीर को हार्मोन, विटामिन डी और सेल्स बनाने के लिए इसकी ज़रूरत है।", "cells", "good", color="#f2c14e")
B("*Liver* khud banata hai zyadatar", "ज़्यादातर कोलेस्ट्रॉल तो लिवर खुद बनाता है। खाने से आने वाला हिस्सा कम होता है।", "liver")
B("*LDL* = bura, nason mein jamta", "एल डी एल को बुरा कोलेस्ट्रॉल कहते हैं। ये ज़्यादा हो तो नसों की दीवार में जमता है।", "drop", "x", color="#e0483e")
B("*HDL* = achha, safai karta", "एच डी एल अच्छा कोलेस्ट्रॉल है। ये ज़्यादा कोलेस्ट्रॉल को वापस लिवर तक ले जाता है।", "drop", "good", color="#3fbf7f")
B("*Triglyceride*: khoon ki charbi", "और ट्राइग्लिसराइड, खून में तैरती चर्बी। ये भी रिपोर्ट में देखी जाती है।", "fat", "warn")
B("Jamaav → nas *patli* → heart attack, stroke", "जब नसों में जमाव बढ़ता है, तो नस पतली होती है। इससे हार्ट अटैक और स्ट्रोक का खतरा बढ़ता है।", "heart", "x")
S(25, "Research: Bharat mein *lagbhag 1 mein 4* adult", "भारत में हुई रिसर्च के हिसाब से लगभग हर चार में से एक बड़े व्यक्ति का कोलेस्ट्रॉल हाई पाया गया है।", suf="%", m="heart", tag="RESEARCH")
B("Aaj: *8 asli wajah* + aasaan plan", "आज देखेंगे हाई कोलेस्ट्रॉल की आठ असली वजह, और उसे कम करने का आसान प्लान। चलो शुरू करते हैं।", "heart", "good")

# ---------- 1 ----------
CH(1, "*Tali hui* aur packet wali cheezein", "वजह नंबर एक: तली हुई और पैकेट वाली चीज़ें।", label="WAJAH")
B("Samose, pakode, *baar baar garam* tel", "समोसे, पकौड़े, और बार बार गरम किया हुआ तेल। इनमें ट्रांस फैट बन सकता है।", "plate", "x")
B("*Trans fat*: LDL badhaye, HDL ghataaye", "ट्रांस फैट सबसे बुरा है: ये बुरा कोलेस्ट्रॉल बढ़ाता है और अच्छा घटाता है।", "drop", "x", color="#e0483e")
B("Biscuit, namkeen, *vanaspati* mein chhupa", "बिस्किट, नमकीन, बेकरी और वनस्पति घी में ये छुपा हो सकता है।", "plate", "warn", tag="DHYAAN DO")
B("Fix: packet par *trans fat 0* dekho", "फिक्स: पैकेट पर ट्रांस फैट और हाइड्रोजनेटेड ऑयल पढ़ो। तेल दोबारा गरम मत करो।", "plate", "good")
B("Bahar ka khaana: *hafte mein 1-2* baar", "बाहर का खाना और फास्ट फूड हफ्ते में एक दो बार से ज़्यादा नहीं।", "plate", "warn")
B("Tadka haan, *talna* kam", "तड़का ठीक है, पर डीप फ्राई हफ्ते में कभी कभी ही।", "plate", "check")

# ---------- 2 ----------
CH(2, "Zyada *ghee, makhan*, red meat", "वजह नंबर दो: ज़्यादा घी, मक्खन, मलाई और रेड मीट।", label="WAJAH")
B("*Saturated fat* → LDL upar", "इनमें सैचुरेटेड फैट ज़्यादा है, जो कई लोगों में बुरा कोलेस्ट्रॉल बढ़ाता है।", "drop", "warn", color="#f2c14e")
B("Thoda ghee theek, *katori bhar* nahi", "थोड़ा घी ठीक है। पर हर रोटी पर घी, और मलाई वाली चीज़ें रोज़, ज़्यादा है।", "plate", "x")
B("Processed meat: *sausage, salami*", "सॉसेज, सलामी जैसे प्रोसेस्ड मीट में फैट और नमक दोनों ज़्यादा।", "plate", "x")
B("Fix: *sarson, moongfali* tel, badal badal kar", "फिक्स: सरसों, मूंगफली या राइस ब्रान जैसे तेल, थोड़ी मात्रा में, बदल बदल कर।", "drop", "good", color="#e8c547")
B("Full cream doodh? *Toned* behtar", "फुल क्रीम दूध की जगह टोंड दूध और घर का दही बेहतर विकल्प हैं।", "glass", "good", level=0.7)
B("Protein: *dal, chana, machhli*, anda", "प्रोटीन के लिए दाल, चना, राजमा, मछली और अंडा बेहतर विकल्प हैं।", "plate", "good")

# ---------- 3 ----------
CH(3, "*Fiber* bahut kam", "वजह नंबर तीन: खाने में फाइबर बहुत कम।", label="WAJAH")
B("Maida, safed chawal, *sabzi kam*", "मैदा, सफेद चावल, और थाली में सब्ज़ी बहुत कम।", "plate", "x")
B("Ghulansheel fiber *cholesterol baandh* leta hai", "घुलनशील फाइबर आंतों में कोलेस्ट्रॉल को बाँध कर बाहर निकालने में मदद करता है।", "intestine", "good")
B("*Oats, jau, isabgol*, rajma", "ओट्स, जौ, इसबगोल, राजमा, सेब और अमरूद में ये फाइबर अच्छा है।", "herb", "good", herb="seeds", color="#c9a23a")
B("Fix: har khaane mein *aadhi thali sabzi*", "फिक्स: हर खाने में आधी थाली सब्ज़ी और सलाद, और रोटी में चोकर वाला आटा।", "plate", "good")
B("Saabut phal, *juice nahi*", "फल साबुत खाओ, जूस नहीं। जूस में फाइबर निकल जाता है, चीनी रह जाती है।", "herb", "check", herb="leaf")
B("Isabgol? *Doctor* se maatra poocho", "इसबगोल या कोई सप्लीमेंट लेना हो, तो मात्रा डॉक्टर से पूछो, और पानी ज़्यादा पियो।", "glass", "check", level=0.8)

# ---------- 4 ----------
CH(4, "*Cheeni* aur maida zyada", "वजह नंबर चार: चीनी और मैदा ज़्यादा।", label="WAJAH")
B("Cheeni → *triglyceride* upar", "ज़्यादा चीनी और मैदा ट्राइग्लिसराइड बढ़ाते हैं, और अच्छा कोलेस्ट्रॉल घटा सकते हैं।", "sugar", "x")
B("Cold drink, mithai, *meethi chai* roz", "कोल्ड ड्रिंक, मिठाई, दिन में चार कप मीठी चाय। सब जुड़ता है।", "chai", "warn")
B("Liver cheeni ko *charbi* banata hai", "लिवर ज़्यादा चीनी को चर्बी में बदल देता है। इसी से फैटी लिवर भी होता है।", "liver", "x")
B("*Packet juice*, flavoured dahi mein bhi cheeni", "पैकेट जूस, फ्लेवर्ड दही और बिस्किट में भी छुपी चीनी होती है।", "sugar", "warn")
B("Fix: *meetha aadha*, phir aur kam", "फिक्स: मीठा पहले आधा करो, फिर और कम। चाय में चीनी धीरे धीरे घटाओ।", "sugar", "good")

# ---------- 5 ----------
CH(5, "Din bhar *baithe* rehna", "वजह नंबर पाँच: दिन भर बैठे रहना, कसरत नहीं।", label="WAJAH")
B("Kam chalna → *HDL kam*", "कम चलने फिरने से अच्छा कोलेस्ट्रॉल कम रहता है।", "muscle", "x")
B("Exercise = *HDL badhaao*", "नियमित कसरत अच्छा कोलेस्ट्रॉल बढ़ाने के सबसे भरोसेमंद तरीकों में से एक है।", "dumbbell", "good", tag="RESEARCH")
B("Hafte mein *150 minute* tez walk", "हफ्ते में डेढ़ सौ मिनट तेज़ चलना, यानी रोज़ लगभग तीस मिनट।", "clock", "good")
B("Saath mein *thodi taakat* wali kasrat", "और हफ्ते में दो दिन थोड़ी ताकत वाली कसरत।", "dumbbell", "good")
B("Har ghante *2 minute* utho", "ऑफिस में हर घंटे दो मिनट उठ कर चलो। सीढ़ियाँ लो।", "clock", "check")
B("Dil ki bimari hai? *Pehle doctor*", "दिल की बीमारी या दर्द हो, तो नई कसरत शुरू करने से पहले डॉक्टर से पूछो।", "heart", "check")

# ---------- 6 ----------
CH(6, "Pet ki *charbi*, zyada wazan", "वजह नंबर छह: पेट की चर्बी और ज़्यादा वज़न।", label="WAJAH")
B("Pet ki charbi *sabse khatarnaak*", "पेट के अंदर की चर्बी सबसे ज़्यादा नुकसान करती है। ये लिवर और खून की चर्बी से जुड़ी है।", "waist", "x", big=True)
B("Patla dikhne wale bhi *high* ho sakte", "और पतले दिखने वाले लोगों का भी कोलेस्ट्रॉल हाई हो सकता है। जाँच सबकी ज़रूरी है।", "scale", "warn")
B("5-10% wazan kam = *report behtar*", "अपने वज़न का पाँच से दस प्रतिशत कम करना भी रिपोर्ट को बेहतर कर सकता है।", "scale", "good")
B("Kamar ka naap: *purush 90 cm* se kam", "भारतीय पुरुषों में कमर नब्बे सेंटीमीटर और महिलाओं में अस्सी सेंटीमीटर से कम रखने की सलाह दी जाती है।", "waist", "check")
B("Fix: *raat ka khaana* halka, jaldi", "फिक्स: रात का खाना हल्का और जल्दी। देर रात स्नैक्स बंद।", "clock", "good")

# ---------- 7 ----------
CH(7, "*Smoking*, sharaab, stress", "वजह नंबर सात: स्मोकिंग, शराब और स्ट्रेस।", label="WAJAH")
B("Smoking → *HDL kam*, nas kharaab", "स्मोकिंग अच्छा कोलेस्ट्रॉल घटाती है और नसों की दीवार को नुकसान पहुँचाती है।", "lungs", "x")
B("*Bidi, hookah*, vape: sab nuksaan", "बीड़ी, हुक्का, वेप, सब नुकसान करते हैं। कोई सुरक्षित तरीका नहीं है।", "lungs", "x")
B("Chhodne ke baad *HDL sudharta*", "अच्छी खबर: स्मोकिंग छोड़ने के बाद अच्छा कोलेस्ट्रॉल सुधरने लगता है।", "lungs", "good")
B("Sharaab → *triglyceride* upar", "शराब ट्राइग्लिसराइड बढ़ाती है, और लिवर पर भी बोझ डालती है।", "glass", "x", level=0.6)
B("Stress, *kam neend* bhi asar", "लगातार स्ट्रेस और कम नींद भी खाने की आदत और कोलेस्ट्रॉल बिगाड़ते हैं।", "brain", "warn")
B("Fix: *7 ghante* neend, 10 min saans", "फिक्स: सात घंटे नींद, और रोज़ दस मिनट गहरी साँस या प्राणायाम।", "bed", "good")

# ---------- 8 ----------
CH(8, "*Khandaani* wajah aur bimariyan", "वजह नंबर आठ: खानदानी वजह और दूसरी बीमारियाँ।", label="WAJAH")
B("*Family history*: genes bhi", "कुछ परिवारों में जीन की वजह से कोलेस्ट्रॉल बहुत कम उम्र में ही हाई होता है।", "cells", "warn", color="#7f8cff")
B("Maa-baap ko *jaldi heart attack*?", "अगर माता पिता या भाई बहन को कम उम्र में हार्ट अटैक हुआ, तो जल्दी जाँच करवाओ।", "heart", "warn", tag="DHYAAN DO")
B("*Thyroid kam*, diabetes, kidney", "थायराइड कम होना, डायबिटीज़ और किडनी की बीमारी भी कोलेस्ट्रॉल बढ़ाती हैं।", "hormone", "warn", color="#ff8a5a")
B("Aankh ke paas *peele daag*? Jaanch karao", "आँखों के पास पीले उभरे दाग कभी कभी बहुत हाई कोलेस्ट्रॉल का इशारा होते हैं। डॉक्टर को दिखाओ।", "eye", "warn")
B("Kuch *dawaiyon* ka asar bhi", "कुछ दवाइयाँ भी असर डाल सकती हैं। पर अपनी दवा खुद से बंद मत करो, डॉक्टर से पूछो।", "pill", "check")
B("Bachchon mein bhi ho sakta hai", "खानदानी हाई कोलेस्ट्रॉल बच्चों में भी हो सकता है। परिवार में हो, तो बच्चों की जाँच के बारे में डॉक्टर से पूछो।", "cells", "check", color="#7f8cff")
B("Yahan *sirf diet* kaafi nahi", "ऐसे में सिर्फ डाइट काफी नहीं होती। डॉक्टर दवाई दे, तो नियमित लेना ज़रूरी है।", "pill", "check")

# ---------- plan ----------
CH(9, "Cholesterol kam karne ka *plan*", "अब बात करते हैं कोलेस्ट्रॉल कम करने के प्लान की।", label="PLAN", of=9)
B("Pehla kadam: *lipid profile* test", "पहला कदम: लिपिड प्रोफाइल टेस्ट। बीस साल के बाद, डॉक्टर जितने अंतराल पर कहें।", "drop", "check", color="#e0483e")
L("Thali ke *3 niyam*", ["Aadhi thali *sabzi, salad*", "Tali cheezein *hafte mein kabhi*", "*Oats, dal, rajma*, phal roz"], "थाली के तीन नियम: आधी थाली सब्ज़ी और सलाद। तली चीज़ें हफ्ते में कभी कभी। ओट्स, दाल, राजमा और फल रोज़।", "plate")
L("Roz ki *3 aadatein*", ["*30 min* tez walk", "Meetha aur maida *aadha*", "Smoking *band*, sharaab kam"], "रोज़ की तीन आदतें: तीस मिनट तेज़ वॉक। मीठा और मैदा आधा। स्मोकिंग बंद, शराब कम।", "clock")
B("Mutthi bhar *akhrot, badaam*", "रोज़ मुट्ठी भर अखरोट या बादाम, बिना नमक वाले, अच्छे फैट देते हैं।", "herb", "good", herb="seeds", color="#b07a45")
B("Ayurveda: *lahsun, methi, arjun* ka zikr", "आयुर्वेद में लहसुन, मेथी दाना और अर्जुन की छाल का ज़िक्र मिलता है। कोई भी चीज़ दवा की तरह लेने से पहले डॉक्टर की सलाह लो।", "herb", tag="AYURVEDA", herb="roots", color="#8b5a2b")
B("Dawai mili? *Khud band* mat karo", "अगर डॉक्टर ने दवाई दी है, तो रिपोर्ट ठीक आने पर भी खुद से बंद मत करो।", "pill", "check")
B("Saath mein *BP aur sugar* bhi check", "कोलेस्ट्रॉल के साथ बी पी और शुगर भी चेक करो। तीनों मिल कर दिल का खतरा तय करते हैं।", "gauge", "check", to=0.5)
B("*3 mahine* baad dobara test", "आदतें बदलने के तीन महीने बाद डॉक्टर की सलाह से फिर से टेस्ट करवाओ, और फर्क देखो।", "clock", "good")
L("*Red flags*: turant hospital", ["Seene mein *dard*, bhaaripan", "Saans phoolna, *paseena*", "Chehra tedha, haath-pair *kamzor*"], "रेड फ्लैग, तुरंत अस्पताल: सीने में दर्द या भारीपन, साँस फूलना और पसीना, या चेहरा टेढ़ा होना और हाथ पैर में कमज़ोरी।", "heart")
B("Chhote badlaav, *bada fayda*", "याद रखो, छोटे छोटे बदलाव रोज़ करो, तो दिल को बड़ा फायदा होता है।", "heart", "good")
beats.append({"type": "comments", "show": "Tumhara *cholesterol* kab check hua tha?", "lines": ["Pichhle saal ✅", "Kabhi nahi 😬", "Pata nahi!"], "tts": "तुम्हारा कोलेस्ट्रॉल आखिरी बार कब चेक हुआ था? कमेंट में बताओ।", "m": "heart"})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो काम का लगा तो लाइक करो, शेयर करो, और ऐसी और वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day80_cholesterol", "day": 80, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Test aur dawai doctor ki salah se. Dawai khud band na karein.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day80_cholesterol.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
print(f"beats={len(beats)} words={sum(len(b['tts'].split()) for b in beats)} -> {out}")
