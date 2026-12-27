#!/usr/bin/env python3
"""Day 68 long: Testosterone kyun girta hai? 8 asli wajah (lifestyle only, no product claims)."""
import json, pathlib

beats = []
def B(show, tts, m=None, fx=None, tag=None, **p):
    b = {"show": show, "tts": tts}
    if m: b["m"] = m
    if fx: b["fx"] = fx
    if tag: b["tag"] = tag
    if p: b["p"] = p
    beats.append(b)
def CH(n, title, tts):
    beats.append({"type": "chapter", "n": n, "of": 8, "label": "WAJAH", "title": title, "tts": tts})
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
B("30 ke baad *energy* kam, pet bada, mood down?", "तीस के बाद एनर्जी कम लगती है, पेट बढ़ रहा है, और मूड बार बार डाउन रहता है?", "bust", tag="TESTOSTERONE", organ="brain")
B("Ek wajah ho sakti hai: *testosterone* ka girna", "इसकी एक वजह हो सकती है: टेस्टोस्टेरोन का धीरे धीरे गिरना।", "hormone", "warn")
B("Testosterone: mardon ka *main hormone*", "टेस्टोस्टेरोन मर्दों का मुख्य हार्मोन है। ये मसल्स, हड्डियों, खून बनने, एनर्जी और मूड में मदद करता है।", "hormone")
B("Banta kahan hai? Signal *dimaag* se aata hai", "ये बनता कैसे है? सिग्नल दिमाग से आता है। दिमाग का एक हिस्सा शरीर को बताता है कि कितना हार्मोन बनाना है।", "brain")
S(1, "30-40 ke baad har saal lagbhag *1%* kam", "तीस चालीस की उम्र के बाद ये हर साल लगभग एक प्रतिशत तक कम हो सकता है। ये नॉर्मल है।", suf="%", m="clock")
B("Par aaj kal *kam umar* mein bhi gir raha hai", "लेकिन आजकल कई जवान लड़कों में भी ये कम मिल रहा है। और इसकी बड़ी वजह है हमारी रोज़ की आदतें।", "battery", "warn", **{"from": 0.9, "to": 0.35})
B("Aaj: *8 asli wajah* + science + plan", "आज इस वीडियो में देखेंगे आठ असली वजहें, हर वजह के पीछे का साइंस, और एक आसान प्लान।", "hormone", "good")
B("Koi *jaadu ki goli* nahi, sirf aadatein", "ध्यान रहे, यहाँ कोई जादू की गोली या प्रोडक्ट नहीं है। सिर्फ लाइफस्टाइल, जो साइंस से साबित है। चलो शुरू करते हैं।", "pill", "x")

# ---------- 1 neend ----------
CH(1, "Kam *neend*", "वजह नंबर एक: कम नींद।")
B("Testosterone ka bada hissa *neend mein* banta hai", "टेस्टोस्टेरोन का बड़ा हिस्सा रात को गहरी नींद में बनता है। सुबह इसका लेवल सबसे ज़्यादा होता है।", "bed", "night")
S(5, "Research: 1 hafta sirf *5 ghante* neend", "एक रिसर्च में जवान मर्दों को एक हफ्ते तक सिर्फ पाँच घंटे सोने दिया गया।", suf=" ghante", m="clock")
S(15, "Din ka testosterone *10-15%* tak gira", "नतीजा? उनका दिन का टेस्टोस्टेरोन दस से पंद्रह प्रतिशत तक गिर गया। ये लगभग दस साल बूढ़े होने जितना असर है।", suf="%", m="battery", **{"from": 0.85, "to": 0.6})
B("Raat bhar *phone*, late night scrolling", "और आजकल सबसे बड़ा नींद चोर है, रात भर फोन चलाना।", "phone", "warn", night=True)
B("Neeli roshni → *melatonin* late", "फोन की नीली रोशनी नींद वाले हार्मोन मेलाटोनिन को देर से बनने देती है। तो नींद देर से और कच्ची आती है।", "brain", "night")
B("Kam neend = zyada *cortisol*, zyada bhookh", "कम नींद से स्ट्रेस हार्मोन कोर्टिसोल बढ़ता है, और भूख वाले हार्मोन भी बिगड़ते हैं।", "hormone", "warn", color="#ff6b6b")
B("Fix: roz *7-8 ghante*, fix time", "फिक्स: रोज़ सात से आठ घंटे की नींद, और सोने उठने का एक तय समय।", "bed", "good")
B("Sone se *1 ghanta pehle* phone door", "सोने से एक घंटा पहले फोन दूर रखो। कमरा अंधेरा और ठंडा रखो।", "phone", "x")
B("Neend: sabse *free* testosterone booster", "सच कहें तो अच्छी नींद सबसे सस्ता और सबसे असरदार तरीका है।", "bed", "check")

# ---------- 2 pet ki charbi ----------
CH(2, "Pet ki *charbi*", "वजह नंबर दो: पेट की चर्बी।")
B("Pet ki charbi sirf *fat* nahi, ek factory hai", "पेट की चर्बी सिर्फ जमा हुआ फैट नहीं है। ये एक तरह की फैक्ट्री की तरह काम करती है।", "fat", "warn")
B("Isme enzyme: *aromatase*", "इस चर्बी में एरोमाटेज़ नाम का एंज़ाइम होता है।", "fat")
B("Testosterone ko *estrogen* mein badal deta hai", "ये एंज़ाइम टेस्टोस्टेरोन को एस्ट्रोजन में बदल देता है। यानी मर्दाना हार्मोन कम, और दूसरा हार्मोन ज़्यादा।", "hormone", "warn", color="#ff8fab")
B("Kam testosterone → aur *zyada charbi*", "और कम टेस्टोस्टेरोन से शरीर में और चर्बी जमा होती है। ये एक गोल चक्कर बन जाता है।", "waist", "warn", big=True)
B("Kamar ka naap: *90 cm* se zyada? Dhyaan do", "भारतीय मर्दों में कमर का नाप नब्बे सेंटीमीटर से ज़्यादा हो, तो ध्यान देने की ज़रूरत है।", "waist", big=True)
B("Achchhi khabar: wazan ghata, *testosterone badha*", "अच्छी खबर ये है कि रिसर्च में वज़न कम करने वाले मर्दों का टेस्टोस्टेरोन बढ़ा हुआ मिला।", "scale", "good")
B("Crash diet nahi, *dheere dheere* 5-10% wazan", "लेकिन क्रैश डाइट नहीं। धीरे धीरे अपने वज़न का पाँच से दस प्रतिशत कम करना काफी फर्क ला सकता है।", "scale")
B("Fix: thali mein *protein + sabzi*", "फिक्स: थाली में आधी सब्ज़ी, एक हिस्सा प्रोटीन, और रोटी चावल थोड़ा कम।", "plate", "good")

# ---------- 3 exercise ----------
CH(3, "Exercise ki *kami*", "वजह नंबर तीन: एक्सरसाइज़ की कमी।")
B("Din bhar *baithe* raho, muscles so jaati hain", "दिन भर कुर्सी पर बैठे रहो तो मसल्स को कोई काम नहीं मिलता।", "muscle", "warn")
B("Muscle ko kaam do, body *signal* samajhti hai", "जब तुम मसल्स पर ज़ोर डालते हो, तो शरीर को सिग्नल मिलता है कि मज़बूत बनना है।", "muscle", "good")
B("Sabse achchha: *weight training*", "रिसर्च में सबसे अच्छा असर वेट ट्रेनिंग, यानी वज़न उठाने वाली एक्सरसाइज़ का दिखा।", "dumbbell", "good")
B("Squat, push-up, *bade muscles* wali exercise", "स्क्वाट, पुश अप, डेडलिफ्ट जैसी एक्सरसाइज़ जो बड़े मसल्स को काम दें।", "dumbbell")
B("Ghar par bhi: *bina gym* ke", "जिम नहीं जा सकते? घर पर स्क्वाट, पुश अप और सीढ़ियाँ चढ़ना भी काम करता है।", "muscle")
B("Lekin *over-training* bhi nuksaan", "लेकिन बहुत ज़्यादा एक्सरसाइज़ और आराम न करना भी हार्मोन गिरा सकता है।", "battery", "warn", **{"from": 0.7, "to": 0.3})
B("Fix: hafte mein *3 din* strength + roz walk", "फिक्स: हफ्ते में तीन दिन स्ट्रेंथ ट्रेनिंग, और रोज़ तीस मिनट तेज़ चलना।", "dumbbell", "check")
B("Har set ke beech *aaram*, raat ko neend", "और याद रखो, मसल्स जिम में नहीं, आराम और नींद में बनते हैं।", "bed", "good")

# ---------- 4 stress ----------
CH(4, "Lagaataar *stress*", "वजह नंबर चार: लगातार स्ट्रेस।")
B("Kaam, EMI, tension: body *alarm mode* mein", "काम का प्रेशर, ईएमआई, घर की टेंशन। शरीर हर समय अलार्म मोड में रहता है।", "brain", "warn")
B("Stress hormone: *cortisol*", "इस हालत में स्ट्रेस हार्मोन कोर्टिसोल लगातार ऊपर रहता है।", "hormone", "warn", color="#ff6b6b")
B("Cortisol upar → *testosterone neeche*", "कोर्टिसोल और टेस्टोस्टेरोन एक झूले की तरह हैं। एक ऊपर जाता है तो दूसरा नीचे आता है।", "gauge", "warn", to=0.9)
B("Body sochti hai: abhi *bachna* zaroori hai", "शरीर सोचता है कि अभी खतरा है, पहले बचना ज़रूरी है। इसलिए बाकी काम धीमे कर देता है।", "bust", organ="brain")
B("Stress → kam neend → aur *zyada stress*", "और स्ट्रेस से नींद खराब होती है, जिससे और स्ट्रेस होता है।", "clock", "warn")
B("Fix: roz *10 minute* dheemi saans", "फिक्स: रोज़ दस मिनट धीमी साँस। चार सेकंड साँस लो, छह सेकंड छोड़ो।", "lungs", "good")
B("Dhoop mein walk, *dosto* se baat", "सुबह धूप में टहलना और दोस्तों परिवार से बात करना भी स्ट्रेस कम करता है।", "sun", "good")
B("Ayurveda: *ashwagandha* par research", "आयुर्वेद में अश्वगंधा को स्ट्रेस के लिए जाना जाता है, और इस पर कुछ रिसर्च भी हुई है।", "herb", tag="AYURVEDA", herb="roots")
B("Lekin koi bhi jadi-booti *doctor ki salah* se", "लेकिन कोई भी जड़ी बूटी खुद से नहीं, डॉक्टर की सलाह से ही लें। खास कर अगर थायराइड या कोई दवाई चल रही हो।", "pill", "warn")

# ---------- 5 sugar ----------
CH(5, "Cheeni aur *packet food*", "वजह नंबर पाँच: चीनी और पैकेट वाला खाना।")
B("Mithai, cold drink, biscuit: *roz roz*", "मिठाई, कोल्ड ड्रिंक, बिस्किट, नमकीन। अगर ये रोज़ का हिस्सा है, तो सुनो।", "sugar", "warn")
B("Sugar spike → *insulin* ka rush", "ज़्यादा चीनी से खून में शुगर तेज़ी से बढ़ती है, और इंसुलिन बार बार ऊपर जाता है।", "cells", "warn", color="#ffffff")
B("Dheere dheere: *insulin resistance*", "धीरे धीरे शरीर इंसुलिन पर ठीक से रिस्पॉन्ड नहीं करता। इसे इंसुलिन रेज़िस्टेंस कहते हैं।", "cells", "warn")
B("Diabetes wale mardon mein *low T* zyada", "रिसर्च में टाइप टू डायबिटीज़ वाले मर्दों में कम टेस्टोस्टेरोन ज़्यादा पाया गया।", "drop", "warn", color="#ff5d73")
B("Packet food: *trans fat*, zyada namak", "पैकेट वाले खाने में ट्रांस फैट, ज़्यादा नमक और खाली कैलोरी होती है।", "salt")
B("Fix: *ghar ka khaana*, sabut anaaj", "फिक्स: ज़्यादातर घर का खाना। साबुत अनाज, दालें, सब्ज़ियाँ, फल।", "plate", "good")
B("Achchha fat: *badaam, akhrot*, desi ghee thoda", "अच्छे फैट भी ज़रूरी हैं: बादाम, अखरोट, बीज, और थोड़ा देसी घी। हार्मोन बनाने में फैट काम आता है।", "herb", "good", herb="seeds", color="#b5794a")
B("Cold drink ki jagah: *chhaas, nimbu paani*", "कोल्ड ड्रिंक की जगह छाछ, नींबू पानी या नारियल पानी।", "glass", "check", color="#f2f6e9")

# ---------- 6 sharaab ----------
CH(6, "Sharaab aur *cigarette*", "वजह नंबर छह: शराब और सिगरेट।")
B("Weekend party: *har hafte*?", "हर वीकेंड पार्टी और हर पार्टी में शराब?", "glass", "warn", color="#d9a441")
B("Alcohol: testosterone banane wale cells par *seedha asar*", "शराब टेस्टोस्टेरोन बनाने वाले सेल्स पर सीधा असर डालती है।", "cells", "x", color="#d9a441")
B("Liver par bojh → hormone ka *balance bigde*", "और लिवर पर बोझ डालती है। लिवर ही हार्मोन्स का हिसाब किताब रखता है।", "liver", "warn", fat=True)
B("Zyada peena → *neend kharab*", "शराब से नींद आती तो है, पर गहरी नींद टूट जाती है। और गहरी नींद में ही हार्मोन बनता है।", "bed", "x")
B("Cigarette: *khoon ki naso* ko nuksaan", "सिगरेट खून की नसों को नुकसान पहुँचाती है, और पूरे शरीर में खून का बहाव कम करती है।", "heart", "warn")
B("Fix: sharaab *band* ya bahut kam", "फिक्स: शराब बंद करो, या कम से कम बहुत कम।", "glass", "x", color="#d9a441")
B("Cigarette chhodne mein *madad* lo", "सिगरेट छोड़ना मुश्किल है, तो डॉक्टर या क्विट लाइन की मदद लो। हर दिन बिना सिगरेट एक जीत है।", "lungs", "good")

# ---------- 7 vitamin d / zinc ----------
CH(7, "Vitamin D aur *zinc* ki kami", "वजह नंबर सात: विटामिन डी और ज़िंक की कमी।")
B("India mein dhoop, phir bhi *Vitamin D kam*", "भारत में इतनी धूप है, फिर भी बहुत से लोगों में विटामिन डी कम मिलता है।", "sun", "warn")
B("Kyun? Din bhar *andar*, AC office", "क्यों? क्योंकि हम दिन भर घर या ऑफिस के अंदर रहते हैं।", "clock")
B("Vitamin D: ek *hormone* ki tarah kaam", "विटामिन डी शरीर में एक हार्मोन की तरह काम करता है। कमी हो तो थकान और कमज़ोरी लग सकती है।", "hormone", color="#ffcf3f")
B("Zinc: testosterone banne mein *zaroori*", "ज़िंक भी टेस्टोस्टेरोन बनने में ज़रूरी मिनरल है।", "cells", color="#9aa7b8")
B("Kami ho tabhi fayda, *zyada lena bekaar*", "लेकिन ध्यान दो: रिसर्च में फायदा तभी दिखा जब पहले से कमी थी। ज़्यादा लेने से एक्स्ट्रा फायदा नहीं होता।", "pill", "warn")
B("Fix: subah *15-20 minute* dhoop", "फिक्स: हफ्ते में कई दिन सुबह पंद्रह से बीस मिनट धूप में हाथ पैर खुले रखो।", "sun", "good")
B("Zinc: *daal, chana, kaddu ke beej*, ande", "ज़िंक के लिए: दालें, चना, कद्दू के बीज, दूध, दही और अंडे।", "herb", "good", herb="seeds", color="#8fae5a")
B("Shak hai? *Blood test*, phir doctor", "कमी का शक है तो ब्लड टेस्ट कराओ। सप्लीमेंट सिर्फ डॉक्टर की सलाह से।", "drop", "check", color="#ff5d73")

# ---------- 8 bimari / boosters ----------
CH(8, "Chhupi bimari aur *nakli boosters*", "वजह नंबर आठ: छुपी बीमारी, दवाइयाँ, और नकली बूस्टर।")
B("Thyroid, diabetes, *liver-kidney* ki bimari", "थायराइड, डायबिटीज़, लिवर या किडनी की बीमारी भी हार्मोन गिरा सकती है।", "kidney", "warn")
B("Kuch dawaiyan bhi *asar* daalti hain", "कुछ दवाइयाँ, जैसे लंबे समय तक स्टेरॉयड या तेज़ दर्द निवारक, भी असर डाल सकती हैं।", "pill", "warn")
B("Isliye: dawai *khud se band* mat karo", "लेकिन इसका मतलब ये नहीं कि दवाई खुद से बंद कर दो। पहले डॉक्टर से बात करो।", "pill", "x")
B("Internet ke *testosterone boosters*?", "और अब बात इंटरनेट पर बिकने वाले टेस्टोस्टेरोन बूस्टर्स की।", "pill", "warn", color="#7c5cff")
B("Zyaadatar ke peeche *pakka science nahi*", "रिसर्च में ज़्यादातर बूस्टर्स के बड़े दावों के पीछे पक्का साइंस नहीं मिला। कुछ में मिलावट भी पाई गई।", "pill", "x", color="#7c5cff")
B("Khud se *hormone injection*: bahut khatarnaak", "और जिम में खुद से हार्मोन इंजेक्शन लेना बहुत खतरनाक है। इससे शरीर का अपना हार्मोन बनना बंद हो सकता है, और दिल पर भी असर हो सकता है।", "heart", "warn")
B("Testosterone check: *subah ka blood test*", "शक है तो सुबह के समय टेस्टोस्टेरोन का ब्लड टेस्ट होता है। रिपोर्ट डॉक्टर ही ठीक से समझा सकते हैं।", "drop", "check", color="#ff5d73")
B("Lakshan + report = *doctor* tay karega", "इलाज की ज़रूरत है या नहीं, ये लक्षण और रिपोर्ट दोनों देखकर डॉक्टर ही तय करेंगे।", "bust", "good", organ="heart")

# ---------- plan ----------
beats.append({"type": "chapter", "n": 9, "of": 9, "label": "PLAN", "title": "Testosterone ka plan: *aaj se*", "tts": "अब बात करते हैं प्लान की, जो तुम आज से शुरू कर सकते हो।"})
L("Raat ka *plan*", ["Roz *7-8 ghante* neend, fix time", "Sone se 1 ghanta pehle *phone door*", "Kamra andhera aur thanda"], "रात का प्लान: रोज़ सात से आठ घंटे की नींद, सोने से एक घंटा पहले फोन दूर, और कमरा अंधेरा और ठंडा।", "bed")
L("Din ka *plan*", ["Subah *15-20 min* dhoop", "Hafte mein *3 din* strength training", "Roz 30 min tez walk"], "दिन का प्लान: सुबह पंद्रह बीस मिनट धूप, हफ्ते में तीन दिन स्ट्रेंथ ट्रेनिंग, और रोज़ तीस मिनट तेज़ चलना।", "dumbbell")
L("Khaane ka *plan*", ["Har meal mein *protein*", "Cheeni, cold drink, packet food *kam*", "Badaam, akhrot, beej, thoda ghee"], "खाने का प्लान: हर खाने में प्रोटीन, चीनी और पैकेट वाला खाना कम, और बादाम, अखरोट, बीज जैसे अच्छे फैट।", "plate")
L("Dimaag ka *plan*", ["Roz *10 min* dheemi saans", "Sharaab band ya bahut kam", "Cigarette chhodne mein madad lo"], "दिमाग का प्लान: रोज़ दस मिनट धीमी साँस, शराब बंद या बहुत कम, और सिगरेट छोड़ने में मदद लो।", "brain")
B("Pet ki charbi *5-10%* kam karo", "और अगर पेट बढ़ा हुआ है, तो धीरे धीरे पाँच से दस प्रतिशत वज़न कम करना सबसे बड़ा कदम है।", "waist", "good")
B("Farak dikhne mein *8-12 hafte* lagenge", "सब्र रखो। इन आदतों का असर दिखने में आठ से बारह हफ्ते लग सकते हैं।", "clock", "good")
B("Har hafte *ek aadat*, ek saath sab nahi", "एक साथ सब कुछ मत बदलो। हर हफ्ते एक आदत पकड़ो।", "battery", "good", **{"from": 0.3, "to": 0.95})
B("Thakaan, udaasi lambi chale? *Doctor se milo*", "और अगर लंबे समय से थकान, उदासी, या मसल्स कमज़ोर हो रही हैं, तो खुद अंदाज़ा मत लगाओ, डॉक्टर से मिलो।", "bust", "warn", organ="brain")
B("Yaad rakho: *jaadu nahi*, roz ki aadatein", "याद रखो, हार्मोन कोई जादू की गोली से नहीं, रोज़ की छोटी आदतों से संभलते हैं।", "hormone", "good")
beats.append({"type": "comments", "show": "In 8 mein se tumhari *sabse badi galti* kaunsi?", "lines": ["Meri neend sabse kam hai", "Pet ki charbi...", "Aaj se walk shuru!"], "tts": "इन आठ में से तुम्हारी सबसे बड़ी वजह कौन सी है? कमेंट में नंबर लिखो। मैं सबके कमेंट पढ़ता हूँ।", "m": "hormone"})
beats.append({"type": "follow", "show": "Aisi aur *science + ayurveda* videos", "tts": "वीडियो अच्छा लगा तो लाइक करो, अपने दोस्तों को भेजो, और ऐसी और साइंस और आयुर्वेद वाली वीडियो के लिए लियोवेदा को फॉलो करो। मिलते हैं अगली वीडियो में।"})

S_ = {"id": "day68_testosterone", "day": 68, "format": "long",
      "disclaimer": "Sirf jaankaari ke liye. Koi dawai, supplement ya hormone doctor ki salah se hi lein.",
      "beats": beats}
out = pathlib.Path(__file__).with_name("day68_testosterone.json")
out.write_text(json.dumps(S_, ensure_ascii=False, indent=0))
words = sum(len(b["tts"].split()) for b in beats)
print(f"beats={len(beats)} words={words} -> {out}")
