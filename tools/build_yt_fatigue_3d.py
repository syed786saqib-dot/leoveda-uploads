"""YouTube long (16:9, full 3D): Hamesha Thakaan Kyun Rehti Hai - 8 Asli Wajah."""
import json, re

def B(show, tts, vis="o3d", **p):
    d = {"say": re.sub(r"\*", "", show), "show": show, "tts": tts, "vis": vis}
    d.update(p)
    return d

def O(show, tts, m, fx="", tag=None, **p):
    return B(show, tts, "o3d", m=m, fx=fx, tags=[[tag, 400, 730]] if tag else [], **p)

def BAT(show, tts, a, b, label):
    return B(show, tts, "o3d", m="battery", **{"from": a, "to": b, "label": label})

def CH(n, title, show, tts):
    return B(show, tts, "chapter", n=n, title=title, kicker=f"WAJAH {n}/8")

beats = [
    # INTRO
    BAT("Subah uthe, aur uthte hi *thake hue*. Dopahar tak battery aadhi. Shaam tak bilkul khatam.", "सुबह उठे, और उठते ही थके हुए। दोपहर तक बैटरी आधी। शाम तक बिल्कुल ख़त्म।", 0.7, 0.1, "BATTERY LOW"),
    O("Kaam mein mann nahi lagta, *seedhiyaan chadho toh saans phoolti* hai, aur har waqt bas letne ka mann.", "काम में मन नहीं लगता, सीढ़ियाँ चढ़ो तो साँस फूलती है, और हर वक़्त बस लेटने का मन।", "bed", "warn", "HAR WAQT THAKAAN"),
    O("Aur log kehte hain, *umar ho gayi hai*. Par thakaan umar ki wajah se kam, aadaton aur kamiyon se zyada hoti hai.", "और लोग कहते हैं, उमर हो गई है। पर थकान उमर की वजह से कम, आदतों और कमियों से ज़्यादा होती है।", "brain", "", "UMAR NAHI"),
    O("Aaj dekhenge, hamesha thakaan rehne ki *aath asli wajah*. Har wajah ke peeche ka science.", "आज देखेंगे, हमेशा थकान रहने की आठ असली वजह। हर वजह के पीछे का साइंस।", "cells", "", "8 ASLI WAJAH"),
    O("Aur end mein, ek *energy plan*, jo kal subah se shuru kar sakte ho.", "और एंड में, एक एनर्जी प्लान, जो कल सुबह से शुरू कर सकते हो।", "battery", "good", "ENERGY PLAN", **{"from": 0.2, "to": 0.95, "label": "ENERGY PLAN"}),
    O("Pehle samjho, energy banti kahan hai. Body ke har cell mein chhote *power house* hote hain, mitochondria.", "पहले समझो, एनर्जी बनती कहाँ है। बॉडी के हर सेल में छोटे पावर हाउस होते हैं, माइटोकॉन्ड्रिया।", "cells", "good", "POWER HOUSE"),
    O("Ye khaane ki sugar aur fat ko, *oxygen* ke saath jalaakar energy banaate hain.", "ये खाने की शुगर और फ़ैट को, ऑक्सीजन के साथ जलाकर एनर्जी बनाते हैं।", "lungs", "good", "KHAANA + OXYGEN"),
    O("Iske liye chahiye: *achchhi neend, paani, iron, vitamins*, aur ek shaant dimaag.", "इसके लिए चाहिए: अच्छी नींद, पानी, आयरन, विटामिन्स, और एक शांत दिमाग़।", "herb", "good", "5 ZAROORI CHEEZEIN"),
    O("Inme se *ek bhi* kam hua, toh body ki battery jaldi khaali hone lagti hai. Ab ek ek karke dekho.", "इनमें से एक भी कम हुआ, तो बॉडी की बैटरी जल्दी ख़ाली होने लगती है। अब एक एक करके देखो।", "battery", "warn", "", **{"from": 0.8, "to": 0.3, "label": "1 BHI KAM?"}),

    # 1 SLEEP
    CH(1, "NEEND KI KAMI", "Wajah number ek. *Neend ki kami*.", "वजह नंबर एक। नींद की कमी।"),
    O("Raat ko ek baje tak phone, subah saat baje alarm. *Chhe ghante* se kam neend, aur sochte ho kaafi hai.", "रात को एक बजे तक फ़ोन, सुबह सात बजे अलार्म। छह घंटे से कम नींद, और सोचते हो काफ़ी है।", "clock", "night", "1 BAJE TAK PHONE", time="01:00"),
    O("Neend mein hi body *repair* hoti hai. Muscles theek hote hain, hormones balance hote hain.", "नींद में ही बॉडी रिपेयर होती है। मसल्स ठीक होते हैं, हॉर्मोन्स बैलेंस होते हैं।", "muscle", "good", "NEEND = REPAIR"),
    O("Aur dimaag ka *safai system* raat mein hi kachra saaf karta hai. Kam neend, toh agle din dimaag bhaari.", "और दिमाग़ का सफ़ाई सिस्टम रात में ही कचरा साफ़ करता है। कम नींद, तो अगले दिन दिमाग़ भारी।", "brain", "warn", "DIMAAG BHAARI"),
    O("Kai log aath ghante bistar mein rehte hain, par neend *baar baar toot-ti* hai. Ye bhi utni hi thakaan deta hai.", "कई लोग आठ घंटे बिस्तर में रहते हैं, पर नींद बार बार टूटती है। ये भी उतनी ही थकान देता है।", "bed", "x", "TOOTI NEEND"),
    O("Zor se kharrate, aur neend mein saans rukti si lage? Ye *sleep apnea* ho sakta hai. Doctor ko zaroor batao.", "ज़ोर से खर्राटे, और नींद में साँस रुकती सी लगे? ये स्लीप एप्निया हो सकता है। डॉक्टर को ज़रूर बताओ।", "lungs", "warn", "KHARRATE?"),
    O("Fix: roz *saat se aath ghante*, aur ek fix time par sona aur uthna.", "फ़िक्स: रोज़ सात से आठ घंटे, और एक फ़िक्स टाइम पर सोना और उठना।", "clock", "good,check", "7-8 GHANTE", time="22:30"),
    O("Sone se ek ghanta pehle *phone band*. Kamra thanda aur andhera.", "सोने से एक घंटा पहले फ़ोन बंद। कमरा ठंडा और अँधेरा।", "phone", "good", "PHONE OFF"),

    # 2 WATER
    CH(2, "PAANI KI KAMI", "Wajah number do. *Paani kam peena*.", "वजह नंबर दो। पानी कम पीना।"),
    O("Din bhar chai, coffee, aur paani? *Do teen glass*. Bas.", "दिन भर चाय, कॉफ़ी, और पानी? दो तीन ग्लास। बस।", "glass", "warn", "SIRF 2-3 GLASS"),
    O("Body ka bada hissa paani hai. Thoda sa bhi kam hua, toh *khoon gaadha* hone lagta hai.", "बॉडी का बड़ा हिस्सा पानी है। थोड़ा सा भी कम हुआ, तो ख़ून गाढ़ा होने लगता है।", "drop", "warn", "KHOON GAADHA", color="#3B8FD9"),
    O("Dil ko zyada zor lagaana padta hai, aur dimaag tak *oxygen kam* pahunchti hai.", "दिल को ज़्यादा ज़ोर लगाना पड़ता है, और दिमाग़ तक ऑक्सीजन कम पहुँचती है।", "heart", "warn", "DIL PE ZOR"),
    O("Research mein, *halki si dehydration* se bhi thakaan, sar dard aur dhyaan ki kami dikhi hai.", "रिसर्च में, हल्की सी डिहाइड्रेशन से भी थकान, सर दर्द और ध्यान की कमी दिखी है।", "brain", "warn", "SAR DARD + THAKAAN"),
    O("Aur aksar hum *pyaas ko bhookh* samajh lete hain. Paani ki jagah biscuit kha lete hain.", "और अक्सर हम प्यास को भूख समझ लेते हैं। पानी की जगह बिस्किट खा लेते हैं।", "stomach", "", "PYAAS YA BHOOKH?"),
    O("Fix: din mein *aath se das glass* paani, garmi mein aur zyada.", "फ़िक्स: दिन में आठ से दस ग्लास पानी, गर्मी में और ज़्यादा।", "glass", "good,check", "8-10 GLASS"),
    O("Simple test: *peshaab ka rang*. Halka peela, matlab theek. Gaadha peela, matlab paani badhao.", "सिंपल टेस्ट: पेशाब का रंग। हल्का पीला, मतलब ठीक। गाढ़ा पीला, मतलब पानी बढ़ाओ।", "kidney", "check", "RANG DEKHO"),
    O("Kidney ya dil ki bimari hai, toh paani kitna peena hai, ye *doctor se* poochho.", "किडनी या दिल की बीमारी है, तो पानी कितना पीना है, ये डॉक्टर से पूछो।", "pill", "check", "DOCTOR SE POOCHHO"),

    # 3 IRON
    CH(3, "KHOON KI KAMI", "Wajah number teen. *Iron aur khoon ki kami*.", "वजह नंबर तीन। आयरन और ख़ून की कमी।"),
    O("Bharat mein *anemia*, yaani khoon ki kami, bahut aam hai. Auraton mein sabse zyada, par mardon mein bhi.", "भारत में एनीमिया, यानी ख़ून की कमी, बहुत आम है। औरतों में सबसे ज़्यादा, पर मर्दों में भी।", "cells", "warn", "ANEMIA"),
    O("Khoon ke laal cells mein *hemoglobin* hota hai. Yahi oxygen ko poori body tak le jaata hai.", "ख़ून के लाल सेल्स में हीमोग्लोबिन होता है। यही ऑक्सीजन को पूरी बॉडी तक ले जाता है।", "cells", "good", "HEMOGLOBIN"),
    O("Iron kam, toh hemoglobin kam. Hemoglobin kam, toh har cell tak *oxygen kam*. Aur energy kam.", "आयरन कम, तो हीमोग्लोबिन कम। हीमोग्लोबिन कम, तो हर सेल तक ऑक्सीजन कम। और एनर्जी कम।", "battery", "warn", "", **{"from": 0.7, "to": 0.2, "label": "OXYGEN KAM"}),
    O("Signs: *chehra aur naakhun peele*, saans phoolna, chakkar, aur thandi hatheli.", "साइन्स: चेहरा और नाख़ून पीले, साँस फूलना, चक्कर, और ठंडी हथेली।", "heart", "warn", "PEELA CHEHRA"),
    O("Kuch logon ko *mitti ya baraf* khaane ka mann karta hai. Ye bhi iron ki kami ka ek sign hai.", "कुछ लोगों को मिट्टी या बर्फ़ खाने का मन करता है। ये भी आयरन की कमी का एक साइन है।", "cells", "", "AJEEB CRAVING"),
    O("Fix: *hari patti wali sabzi*, chana, rajma, gud, anaar. Non-veg ho toh ande aur kaleji.", "फ़िक्स: हरी पत्ती वाली सब्ज़ी, चना, राजमा, गुड़, अनार। नॉन-वेज हो तो अंडे और कलेजी।", "herb", "good,check", "IRON WALA KHAANA"),
    O("Saath mein *nimbu ya aamla*. Vitamin C se iron zyada absorb hota hai.", "साथ में नींबू या आँवला। विटामिन सी से आयरन ज़्यादा एब्ज़ॉर्ब होता है।", "herb", "good", "NIMBU + IRON", color="#E0A82E"),
    O("Aur khaane ke *turant baad chai* mat piyo. Chai iron ko rokti hai. Ek ghante ka gap rakho.", "और खाने के तुरंत बाद चाय मत पियो। चाय आयरन को रोकती है। एक घंटे का गैप रखो।", "chai", "x", "KHAANE KE BAAD CHAI?"),
    O("Iron ki goli *khud se* mat lo. Pehle blood test, phir doctor ki salah.", "आयरन की गोली ख़ुद से मत लो। पहले ब्लड टेस्ट, फिर डॉक्टर की सलाह।", "pill", "check", "PEHLE TEST"),

    # 4 B12 / VIT D
    CH(4, "B12 AUR VITAMIN D", "Wajah number chaar. *Vitamin B12 aur Vitamin D* ki kami.", "वजह नंबर चार। विटामिन बी ट्वेल्व और विटामिन डी की कमी।"),
    O("Ye do vitamins, Bharat mein *sabse zyada* kam paaye jaate hain. Aur zyaadatar logon ko pata bhi nahi.", "ये दो विटामिन्स, भारत में सबसे ज़्यादा कम पाए जाते हैं। और ज़्यादातर लोगों को पता भी नहीं।", "pill", "warn", "CHHUPI KAMI"),
    O("*B12* nerves aur khoon banaane ke liye zaroori hai. Kami se thakaan, haath pair mein jhunjhunahat, aur bhoolna.", "बी ट्वेल्व नर्व्स और ख़ून बनाने के लिए ज़रूरी है। कमी से थकान, हाथ पैर में झुनझुनाहट, और भूलना।", "nerve", "warn", "B12 LOW"),
    O("B12 zyaadatar *doodh, dahi, ande aur non-veg* mein milta hai. Isliye shakahaari logon mein risk zyada.", "बी ट्वेल्व ज़्यादातर दूध, दही, अंडे और नॉन-वेज में मिलता है। इसलिए शाकाहारी लोगों में रिस्क ज़्यादा।", "glass", "", "SHAKAHAARI = RISK"),
    O("Aur *Vitamin D*? Ye dhoop se banta hai. Par hum din bhar andar, office aur ghar mein.", "और विटामिन डी? ये धूप से बनता है। पर हम दिन भर अंदर, ऑफ़िस और घर में।", "bone", "warn", "DHOOP NAHI"),
    O("Vitamin D kam, toh *haddiyon aur muscles* mein dard, kamzori, aur low mood.", "विटामिन डी कम, तो हड्डियों और मसल्स में दर्द, कमज़ोरी, और लो मूड।", "joint", "warn", "HADDI + MUSCLE DARD"),
    O("Fix: roz *doodh, dahi, chhaas*. Ande khaate ho toh roz ek do.", "फ़िक्स: रोज़ दूध, दही, छाछ। अंडे खाते हो तो रोज़ एक दो।", "glass", "good,check", "DOODH + DAHI"),
    O("Aur din mein *pandrah se bees minute* dhoop, haath aur chehre par.", "और दिन में पंद्रह से बीस मिनट धूप, हाथ और चेहरे पर।", "bone", "good", "15-20 MIN DHOOP"),
    O("Thakaan lambi chal rahi hai, toh *B12 aur Vitamin D ka test* karao. Supplement sirf doctor ki salah par.", "थकान लंबी चल रही है, तो बी ट्वेल्व और विटामिन डी का टेस्ट कराओ। सप्लीमेंट सिर्फ़ डॉक्टर की सलाह पर।", "pill", "check", "TEST KARAO"),

    # 5 SUGAR CRASH
    CH(5, "SUGAR CRASH", "Wajah number paanch. *Galat khaana aur sugar crash*.", "वजह नंबर पाँच। ग़लत खाना और शुगर क्रैश।"),
    O("Subah *chai biscuit*. Dopahar bhaari chawal. Shaam ko samosa aur meethi chai.", "सुबह चाय बिस्किट। दोपहर भारी चावल। शाम को समोसा और मीठी चाय।", "chai", "", "CHAI + BISCUIT"),
    O("Maida aur cheeni jaldi pachte hain. Khoon mein *sugar tezi se upar* jaati hai. Thodi der energy.", "मैदा और चीनी जल्दी पचते हैं। ख़ून में शुगर तेज़ी से ऊपर जाती है। थोड़ी देर एनर्जी।", "cells", "sugar", "SUGAR UPAR"),
    O("Phir body bahut saara *insulin* chhodti hai, aur sugar utni hi tezi se neeche gir jaati hai.", "फिर बॉडी बहुत सारा इंसुलिन छोड़ती है, और शुगर उतनी ही तेज़ी से नीचे गिर जाती है।", "hormone", "warn", "INSULIN"),
    O("Isi ko *sugar crash* kehte hain. Neend aana, chidchidapan, aur phir se meetha khaane ka mann.", "इसी को शुगर क्रैश कहते हैं। नींद आना, चिड़चिड़ापन, और फिर से मीठा खाने का मन।", "battery", "warn", "", **{"from": 0.9, "to": 0.15, "label": "SUGAR CRASH"}),
    O("Dopahar ke khaane ke baad *aankhein bhaari*? Aksar ye bhaari, refined khaane ka asar hai.", "दोपहर के खाने के बाद आँखें भारी? अक्सर ये भारी, रिफ़ाइंड खाने का असर है।", "clock", "", "2 BAJE KI NEEND", time="14:30"),
    O("Aur *protein kam* ho, toh pet jaldi khaali, energy jaldi khatam.", "और प्रोटीन कम हो, तो पेट जल्दी ख़ाली, एनर्जी जल्दी ख़त्म।", "stomach", "warn", "PROTEIN KAM"),
    O("Fix: har meal mein *protein*. Daal, paneer, dahi, chana, ande.", "फ़िक्स: हर मील में प्रोटीन। दाल, पनीर, दही, चना, अंडे।", "muscle", "good,check", "HAR MEAL PROTEIN"),
    O("Maida ki jagah *mota anaaj*. Bajra, jowar, daliya, brown rice. Ye dheere pachte hain, energy dheere dheere milti hai.", "मैदा की जगह मोटा अनाज। बाजरा, ज्वार, दलिया, ब्राउन राइस। ये धीरे पचते हैं, एनर्जी धीरे धीरे मिलती है।", "herb", "good", "MOTA ANAAJ"),
    O("Aur thaali ka *aadha hissa sabzi*. Chai mein cheeni aadhi.", "और थाली का आधा हिस्सा सब्ज़ी। चाय में चीनी आधी।", "herb", "good", "AADHI THAALI SABZI"),

    # 6 SITTING
    CH(6, "DIN BHAR BAITHNA", "Wajah number chhe. *Din bhar baithe rehna*.", "वजह नंबर छह। दिन भर बैठे रहना।"),
    O("Ajeeb lagta hai, par *jitna kam chaloge, utna zyada thakoge*.", "अजीब लगता है, पर जितना कम चलोगे, उतना ज़्यादा थकोगे।", "muscle", "warn", "KAM CHALO = ZYADA THAKO"),
    O("Din bhar kursi aur sofa. Muscles kamzor, *khoon ka bahaav dheema*.", "दिन भर कुर्सी और सोफ़ा। मसल्स कमज़ोर, ख़ून का बहाव धीमा।", "heart", "warn", "BAHAAV DHEEMA"),
    O("Exercise se cells mein *naye power house* bante hain. Body ki energy factory badi hoti hai.", "एक्सरसाइज़ से सेल्स में नए पावर हाउस बनते हैं। बॉडी की एनर्जी फ़ैक्ट्री बड़ी होती है।", "cells", "good", "ZYADA POWER HOUSE"),
    O("Research mein, thake hue logon ne *halki exercise* shuru ki, toh kuch hafton mein thakaan kam hui.", "रिसर्च में, थके हुए लोगों ने हल्की एक्सरसाइज़ शुरू की, तो कुछ हफ़्तों में थकान कम हुई।", "dumbbell", "good", "HALKI EXERCISE"),
    O("Aur exercise se *neend bhi gehri* hoti hai. Double fayda.", "और एक्सरसाइज़ से नींद भी गहरी होती है। डबल फ़ायदा।", "bed", "good", "NEEND BHI BEHTAR"),
    O("Fix: roz *tees minute* tez walk. Shuruaat das minute se bhi chalegi.", "फ़िक्स: रोज़ तीस मिनट तेज़ वॉक। शुरुआत दस मिनट से भी चलेगी।", "muscle", "good,check", "30 MIN WALK"),
    O("Office mein *har ghante*, do minute khade ho jao, thoda chalo, stretch karo.", "ऑफ़िस में हर घंटे, दो मिनट खड़े हो जाओ, थोड़ा चलो, स्ट्रेच करो।", "clock", "good", "HAR GHANTE UTHO", time="11:00"),
    O("Hafte mein do teen din *halka weight* ya surya namaskar. Muscle bani, toh energy bani.", "हफ़्ते में दो तीन दिन हल्का वेट या सूर्य नमस्कार। मसल बनी, तो एनर्जी बनी।", "dumbbell", "good", "STRENGTH"),

    # 7 STRESS
    CH(7, "DIMAAG KI THAKAAN", "Wajah number saat. *Stress aur dimaag ki thakaan*.", "वजह नंबर सात। स्ट्रेस और दिमाग़ की थकान।"),
    O("Kai baar body nahi, *dimaag thaka* hota hai. Kaam ka pressure, paise ki tension, ghar ki chinta.", "कई बार बॉडी नहीं, दिमाग़ थका होता है। काम का प्रेशर, पैसे की टेंशन, घर की चिंता।", "brain", "warn", "DIMAAG THAKA"),
    O("Lagaataar stress mein body *cortisol* chhodti rehti hai. Body hamesha alert mode mein.", "लगातार स्ट्रेस में बॉडी कोर्टिसोल छोड़ती रहती है। बॉडी हमेशा अलर्ट मोड में।", "hormone", "warn", "CORTISOL"),
    O("Alert mode mein energy *bahut kharch* hoti hai. Shaam tak tank khaali.", "अलर्ट मोड में एनर्जी बहुत ख़र्च होती है। शाम तक टैंक ख़ाली।", "battery", "warn", "", **{"from": 0.8, "to": 0.15, "label": "TANK KHAALI"}),
    O("Aur phone par din bhar *notifications, news, reels*. Dimaag ko ek pal aaraam nahi.", "और फ़ोन पर दिन भर नोटिफ़िकेशन्स, न्यूज़, रील्स। दिमाग़ को एक पल आराम नहीं।", "phone", "warn", "NON-STOP INPUT"),
    O("Agar thakaan ke saath *udaasi*, kisi cheez mein mann na lagna, do hafte se zyada? Ye depression ka sign bhi ho sakta hai.", "अगर थकान के साथ उदासी, किसी चीज़ में मन न लगना, दो हफ़्ते से ज़्यादा? ये डिप्रेशन का साइन भी हो सकता है।", "brain", "warn", "UDAASI?"),
    O("Iske liye *doctor ya counsellor* se baat karna kamzori nahi, samajhdaari hai.", "इसके लिए डॉक्टर या काउंसलर से बात करना कमज़ोरी नहीं, समझदारी है।", "heart", "check", "BAAT KARO"),
    O("Fix: din mein *do baar paanch minute*, dheemi saans. Chaar second andar, chhe second bahar.", "फ़िक्स: दिन में दो बार पाँच मिनट, धीमी साँस। चार सेकंड अंदर, छह सेकंड बाहर।", "lungs", "good,check", "4 IN, 6 OUT"),
    O("Kaam ke beech chhote break. Aur din mein *ek ghanta bina phone*.", "काम के बीच छोटे ब्रेक। और दिन में एक घंटा बिना फ़ोन।", "phone", "good", "1 GHANTA NO PHONE"),

    # 8 HIDDEN DISEASE
    CH(8, "CHHUPI BIMARI", "Wajah number aath. *Chhupi hui bimari*.", "वजह नंबर आठ। छुपी हुई बीमारी।"),
    O("Sab theek kar liya, phir bhi thakaan? Toh body kisi *andar ki problem* ka signal de rahi ho sakti hai.", "सब ठीक कर लिया, फिर भी थकान? तो बॉडी किसी अंदर की प्रॉब्लम का सिग्नल दे रही हो सकती है।", "brain", "warn", "SIGNAL SAMJHO"),
    O("Pehla: *thyroid*. Thyroid dheema ho, toh thakaan, wazan badhna, thand lagna, aur baal jhadna.", "पहला: थायरॉइड। थायरॉइड धीमा हो, तो थकान, वज़न बढ़ना, ठंड लगना, और बाल झड़ना।", "hormone", "warn", "THYROID"),
    O("Doosra: *sugar*. Baar baar peshaab, bahut pyaas, aur thakaan, ye diabetes ke shuruaati sign ho sakte hain.", "दूसरा: शुगर। बार बार पेशाब, बहुत प्यास, और थकान, ये डायबिटीज़ के शुरुआती साइन हो सकते हैं।", "cells", "sugar", "SUGAR?"),
    O("Teesra: *liver, kidney*, ya dil ki koi kamzori. Ye bhi pehle thakaan se hi dikhti hain.", "तीसरा: लिवर, किडनी, या दिल की कोई कमज़ोरी। ये भी पहले थकान से ही दिखती हैं।", "liver", "warn", "LIVER + KIDNEY"),
    O("Aur kuch *dawaiyan* bhi thakaan deti hain. Jaise kuch BP aur allergy ki dawai.", "और कुछ दवाइयाँ भी थकान देती हैं। जैसे कुछ बीपी और एलर्जी की दवाई।", "pill", "", "DAWAI KA ASAR"),
    O("Fix: thakaan *teen chaar hafte* se zyada? Doctor se milo, aur ek basic checkup karao.", "फ़िक्स: थकान तीन चार हफ़्ते से ज़्यादा? डॉक्टर से मिलो, और एक बेसिक चेकअप कराओ।", "heart", "check", "3-4 HAFTE = CHECKUP"),
    O("Aam taur par: *CBC, thyroid, sugar, B12, Vitamin D*. Kaunse test karaane hain, ye doctor tay karenge.", "आम तौर पर: सी बी सी, थायरॉइड, शुगर, बी ट्वेल्व, विटामिन डी। कौन से टेस्ट कराने हैं, ये डॉक्टर तय करेंगे।", "pill", "check", "BASIC TESTS"),
    O("Aur agar thakaan ke saath *wazan bina wajah kam* ho raha ho, ya bukhaar rehta ho, toh der mat karo.", "और अगर थकान के साथ वज़न बिना वजह कम हो रहा हो, या बुख़ार रहता हो, तो देर मत करो।", "scale", "warn", "DER MAT KARO"),

    # PLAN
    B("Ab suno, kal subah se *energy plan*.", "अब सुनो, कल सुबह से एनर्जी प्लान।", "chapter", n=9, title="ENERGY PLAN", kicker="KAL SE SHURU"),
    O("Ek: *saat se aath ghante* neend, roz same time.", "एक: सात से आठ घंटे नींद, रोज़ सेम टाइम।", "bed", "good", "1. NEEND"),
    O("Do: uthte hi *do glass paani*, din bhar aath glass.", "दो: उठते ही दो ग्लास पानी, दिन भर आठ ग्लास।", "glass", "good", "2. PAANI"),
    O("Teen: subah *dhoop*, aur tees minute walk.", "तीन: सुबह धूप, और तीस मिनट वॉक।", "muscle", "good", "3. DHOOP + WALK"),
    O("Chaar: har meal mein *protein*, maida aur cheeni kam.", "चार: हर मील में प्रोटीन, मैदा और चीनी कम।", "stomach", "good", "4. PROTEIN"),
    O("Paanch: *hari sabzi, chana, gud*, saath mein nimbu.", "पाँच: हरी सब्ज़ी, चना, गुड़, साथ में नींबू।", "herb", "good", "5. IRON"),
    O("Chhe: din mein do baar *dheemi saans*, aur ek ghanta bina phone.", "छह: दिन में दो बार धीमी साँस, और एक घंटा बिना फ़ोन।", "lungs", "good", "6. DIMAAG SHAANT"),
    O("Ayurveda mein *ashwagandha* ko thakaan aur stress ke liye jaana jaata hai. Par ise bhi doctor ki salah se hi lo.", "आयुर्वेद में अश्वगंधा को थकान और स्ट्रेस के लिए जाना जाता है। पर इसे भी डॉक्टर की सलाह से ही लो।", "herb", "good", "ASHWAGANDHA", herb="root", color="#C98B4B"),
    O("Aur raat ko *bhige hue badaam aur khajoor*. Ek purani desi aadat, jo khaane mein taaqat jodti hai.", "और रात को भीगे हुए बादाम और खजूर। एक पुरानी देसी आदत, जो खाने में ताक़त जोड़ती है।", "herb", "good", "BADAAM + KHAJOOR", herb="seeds", color="#A0652E"),
    O("Sab ek din mein mat badlo. *Har hafte ek aadat*. Do teen hafte mein farak khud mehsoos karoge.", "सब एक दिन में मत बदलो। हर हफ़्ते एक आदत। दो तीन हफ़्ते में फ़र्क़ ख़ुद महसूस करोगे।", "battery", "good", "", **{"from": 0.25, "to": 0.95, "label": "ENERGY FULL"}),
    O("Ye video *jaankari* ke liye hai. Koi bimari ho ya dawai chal rahi ho, toh doctor ki salah sabse pehle.", "ये वीडियो जानकारी के लिए है। कोई बीमारी हो या दवाई चल रही हो, तो डॉक्टर की सलाह सबसे पहले।", "pill", "check", "DOCTOR PEHLE"),
    B("In aath mein se, tumhari *thakaan ki wajah* kaun si lagti hai? Comment mein number likho.", "इन आठ में से, तुम्हारी थकान की वजह कौन सी लगती है? कमेंट में नंबर लिखो।", "comments"),
    B("Video achchha laga toh *like aur subscribe* karo. Aisi research wali videos ke liye, Leoveda!", "वीडियो अच्छा लगा तो लाइक और सब्सक्राइब करो। ऐसी रिसर्च वाली वीडियोज़ के लिए, लियोवेदा!", "follow"),
]

topic = {"id": "yt_long_fatigue_3d", "style": "wide3d", "title": "Hamesha Thakaan Kyun Rehti Hai | 8 Asli Wajah | 3D",
         "slug": "YT_Long_Fatigue_3D", "post_caption": "", "hashtags": [], "beats": beats}

if __name__ == "__main__":
    path = "/home/user/topics_viral.json"
    data = json.load(open(path))
    data = [t for t in data if t["id"] != topic["id"]] + [topic]
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
    print("beats:", len(beats), "words:", sum(len(b["say"].split()) for b in beats))
