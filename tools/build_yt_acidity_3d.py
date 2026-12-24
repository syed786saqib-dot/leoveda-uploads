"""YouTube long (16:9, full 3D): Acidity Aur Gas - 8 Galtiyan Jo Roz Karte Ho."""
import json, re

def B(show, tts, vis="o3d", **p):
    d = {"say": re.sub(r"\*", "", show), "show": show, "tts": tts, "vis": vis}
    d.update(p)
    return d

def O(show, tts, m, fx="", tag=None, **p):
    return B(show, tts, "o3d", m=m, fx=fx, tags=[[tag, 400, 730]] if tag else [], **p)

def CH(n, title, show, tts):
    return B(show, tts, "chapter", n=n, title=title, kicker=f"GALTI {n}/8")

beats = [
    # INTRO
    O("Khaana khaaya, aur aadhe ghante mein *seene mein jalan*. Khatti dakaar, pet phoola hua.", "खाना खाया, और आधे घंटे में सीने में जलन। खट्टी डकार, पेट फूला हुआ।", "stomach", "reflux,warn", "SEENE MEIN JALAN"),
    O("Phir ek *antacid ki goli*, ya ek chammach syrup. Aur agle din, wahi kahaani.", "फिर एक एंटासिड की गोली, या एक चम्मच सिरप। और अगले दिन, वही कहानी।", "pill", "", "ROZ KI GOLI?"),
    O("Acidity aur gas aaj *har ghar* ki problem hai. Par zyaadatar wajah, hamari roz ki aadatein hain.", "एसिडिटी और गैस आज हर घर की प्रॉब्लम है। पर ज़्यादातर वजह, हमारी रोज़ की आदतें हैं।", "stomach", "warn", "HAR GHAR KI PROBLEM"),
    O("Aaj dekhenge, *aath galtiyan* jo hum roz karte hain, aur jo acidity aur gas badhaati hain.", "आज देखेंगे, आठ ग़लतियाँ जो हम रोज़ करते हैं, और जो एसिडिटी और गैस बढ़ाती हैं।", "stomach", "", "8 GALTIYAN"),
    O("Aur end mein, ek *pet ka plan*, jo aaj se shuru kar sakte ho.", "और एंड में, एक पेट का प्लान, जो आज से शुरू कर सकते हो।", "stomach", "good", "PET KA PLAN"),
    O("Pehle samjho. Pet mein *tez acid* banta hai. Ye khaane ko todta hai, aur keetanu maarta hai.", "पहले समझो। पेट में तेज़ एसिड बनता है। ये खाने को तोड़ता है, और कीटाणु मारता है।", "stomach", "good", "PET KA ACID"),
    O("Pet ki deewaar par ek *mote balgam ki parat* hoti hai, jo use is acid se bachaati hai.", "पेट की दीवार पर एक मोटे बलगम की परत होती है, जो उसे इस एसिड से बचाती है।", "stomach", "good", "SURAKSHA PARAT"),
    O("Aur pet aur khaane ki nali ke beech ek *chhota darwaaza* hai, ek muscle ka valve. Ye acid ko upar nahi aane deta.", "और पेट और खाने की नली के बीच एक छोटा दरवाज़ा है, एक मसल का वाल्व। ये एसिड को ऊपर नहीं आने देता।", "stomach", "", "VALVE"),
    O("Jab ye darwaaza *dheela* hota hai, ya pet par dabaav badhta hai, toh acid upar aata hai. Yahi seene ki jalan hai.", "जब ये दरवाज़ा ढीला होता है, या पेट पर दबाव बढ़ता है, तो एसिड ऊपर आता है। यही सीने की जलन है।", "stomach", "reflux,warn", "ACID UPAR"),
    O("Aur gas? Woh aati hai *nigli hui hawa* se, aur aanton mein khaane ke sadne se. Ab dekho galtiyan.", "और गैस? वो आती है निगली हुई हवा से, और आँतों में खाने के सड़ने से। अब देखो ग़लतियाँ।", "intestine", "", "GAS KAHAN SE?"),

    # 1 EAT AND LIE DOWN
    CH(1, "KHAAKE SEEDHA LETNA", "Galti number ek. *Khaana khaake seedha let jaana*.", "ग़लती नंबर एक। खाना खाके सीधा लेट जाना।"),
    O("Raat das baje dinner, aur saadhe das baje *bistar*. Ya dopahar ke khaane ke baad sofa.", "रात दस बजे डिनर, और साढ़े दस बजे बिस्तर। या दोपहर के खाने के बाद सोफ़ा।", "bed", "warn", "KHAAYA AUR LETA"),
    O("Khada ya baitha ho, toh *gravity* acid ko neeche rakhti hai.", "खड़े या बैठे हो, तो ग्रैविटी एसिड को नीचे रखती है।", "stomach", "good", "GRAVITY"),
    O("Par lete hi, bhara hua pet aur acid, dono *ek level* par. Darwaaza thoda dheela, aur acid upar.", "पर लेटते ही, भरा हुआ पेट और एसिड, दोनों एक लेवल पर। दरवाज़ा थोड़ा ढीला, और एसिड ऊपर।", "stomach", "reflux,warn", "LETE = ACID UPAR"),
    O("Isliye zyaadatar logon ko jalan *raat mein* hoti hai. Khaansi, gale mein khatta paani, aur toota hua neend.", "इसलिए ज़्यादातर लोगों को जलन रात में होती है। खाँसी, गले में खट्टा पानी, और टूटी हुई नींद।", "clock", "night", "RAAT KI JALAN", time="01:00"),
    O("Fix: khaane aur sone mein *do se teen ghante* ka gap.", "फ़िक्स: खाने और सोने में दो से तीन घंटे का गैप।", "clock", "good,check", "2-3 GHANTE GAP", time="20:00"),
    O("Khaane ke baad *das minute ki halki walk*. Pachan bhi tez, aur acid neeche.", "खाने के बाद दस मिनट की हल्की वॉक। पाचन भी तेज़, और एसिड नीचे।", "intestine", "good", "10 MIN WALK"),
    O("Raat ko jalan hoti hai, toh *sir ki taraf* palang thoda ooncha karo. Aur baayin karwat sona aksar madad karta hai.", "रात को जलन होती है, तो सिर की तरफ़ पलंग थोड़ा ऊँचा करो। और बाईं करवट सोना अक्सर मदद करता है।", "bed", "good", "SIR OONCHA"),

    # 2 OVEREATING / FAST EATING
    CH(2, "JALDI AUR ZYADA KHAANA", "Galti number do. *Jaldi jaldi, aur pet bhar ke khaana*.", "ग़लती नंबर दो। जल्दी जल्दी, और पेट भर के खाना।"),
    O("Paanch minute mein *poori thaali* khatam. Phone haath mein, aur khaana bina chabaaye andar.", "पाँच मिनट में पूरी थाली ख़त्म। फ़ोन हाथ में, और खाना बिना चबाए अंदर।", "clock", "warn", "5 MINUTE MEIN THAALI", time="13:00"),
    O("Jaldi khaane mein hum *bahut saari hawa* bhi nigal jaate hain. Yahi hawa baad mein gas aur dakaar banti hai.", "जल्दी खाने में हम बहुत सारी हवा भी निगल जाते हैं। यही हवा बाद में गैस और डकार बनती है।", "stomach", "warn", "HAWA NIGALNA"),
    O("Aur pet ko bharne ka signal dimaag tak pahunchne mein *lagbhag bees minute* lagte hain. Tab tak hum zyada kha chuke hote hain.", "और पेट को भरने का सिग्नल दिमाग़ तक पहुँचने में लगभग बीस मिनट लगते हैं। तब तक हम ज़्यादा खा चुके होते हैं।", "brain", "", "20 MIN SIGNAL"),
    O("Bhara hua pet, *gubbaare* ki tarah, upar ke darwaaze par dabaav daalta hai.", "भरा हुआ पेट, गुब्बारे की तरह, ऊपर के दरवाज़े पर दबाव डालता है।", "stomach", "reflux,warn", "PET PE DABAAV"),
    O("Bina chabaaya khaana, pet aur aanton ko *double mehnat* karwata hai. Bhaaripan aur gas.", "बिना चबाया खाना, पेट और आँतों को डबल मेहनत करवाता है। भारीपन और गैस।", "intestine", "warn", "DOUBLE MEHNAT"),
    O("Fix: har niwaala *achchhe se chabao*. Khaane ko kam se kam bees minute do.", "फ़िक्स: हर निवाला अच्छे से चबाओ। खाने को कम से कम बीस मिनट दो।", "clock", "good,check", "20 MINUTE KHAANA", time="13:20"),
    O("Pet ko *aadha khaane se*, chauthai paani se, aur chauthai khaali rakho. Ayurveda mein yahi niyam bataya gaya hai.", "पेट को आधा खाने से, चौथाई पानी से, और चौथाई ख़ाली रखो। आयुर्वेद में यही नियम बताया गया है।", "herb", "good", "AADHA PET"),
    O("Aur khaate waqt *phone aur TV band*. Dhyaan khaane par.", "और खाते वक़्त फ़ोन और टीवी बंद। ध्यान खाने पर।", "phone", "x", "NO PHONE"),

    # 3 EMPTY STOMACH CHAI
    CH(3, "KHAALI PET CHAI", "Galti number teen. *Khaali pet chai, aur din bhar chai*.", "ग़लती नंबर तीन। ख़ाली पेट चाय, और दिन भर चाय।"),
    O("Subah uthte hi *kadak chai*, kabhi saath mein ek cigarette. Aur din mein paanch chhe cup.", "सुबह उठते ही कड़क चाय, कभी साथ में एक सिगरेट। और दिन में पाँच छह कप।", "chai", "warn", "5-6 CUP CHAI"),
    O("Chai aur coffee ka caffeine, kai logon mein pet ka *acid badhaata* hai, aur upar wale darwaaze ko dheela kar sakta hai.", "चाय और कॉफ़ी का कैफ़ीन, कई लोगों में पेट का एसिड बढ़ाता है, और ऊपर वाले दरवाज़े को ढीला कर सकता है।", "stomach", "reflux,warn", "CAFFEINE + ACID"),
    O("Khaali pet, pet mein khaana nahi. Toh acid aur chai, *seedha pet ki deewaar* par.", "ख़ाली पेट, पेट में खाना नहीं। तो एसिड और चाय, सीधा पेट की दीवार पर।", "stomach", "x", "KHAALI PET = JALAN"),
    O("Aur chai ke saath *biscuit, rusk, namkeen*. Maida aur tel, acidity ko aur badhaate hain.", "और चाय के साथ बिस्किट, रस्क, नमकीन। मैदा और तेल, एसिडिटी को और बढ़ाते हैं।", "fat", "warn", "CHAI + BISCUIT"),
    O("Fix: subah pehle *ek do glass gunguna paani*.", "फ़िक्स: सुबह पहले एक दो ग्लास गुनगुना पानी।", "glass", "good,check", "PEHLE PAANI"),
    O("Chai, *nashte ke saath ya baad* mein. Khaali pet nahi.", "चाय, नाश्ते के साथ या बाद में। ख़ाली पेट नहीं।", "chai", "good", "NASHTE KE SAATH"),
    O("Din mein *do cup* tak rakho. Baaki time, saunf ka paani ya chhaas.", "दिन में दो कप तक रखो। बाक़ी टाइम, सौंफ़ का पानी या छाछ।", "glass", "good", "MAX 2 CUP"),

    # 4 SPICY OILY
    CH(4, "TEL AUR MIRCH", "Galti number chaar. *Tel, mirch aur bhaari khaana*.", "ग़लती नंबर चार। तेल, मिर्च और भारी खाना।"),
    O("Samose, pakode, chhole bhature, *teekhi biryani*. Swaad zabardast, aur raat ko jalan bhi zabardast.", "समोसे, पकौड़े, छोले भटूरे, तीखी बिरयानी। स्वाद ज़बरदस्त, और रात को जलन भी ज़बरदस्त।", "fat", "warn", "TEL + MIRCH"),
    O("Tala hua khaana pet mein *der tak* rukta hai. Pet der se khaali hota hai, aur acid ko upar aane ka zyada time milta hai.", "तला हुआ खाना पेट में देर तक रुकता है। पेट देर से ख़ाली होता है, और एसिड को ऊपर आने का ज़्यादा टाइम मिलता है।", "stomach", "warn", "DER TAK RUKTA"),
    O("Aur fat, upar wale darwaaze ko *dheela* karta hai.", "और फ़ैट, ऊपर वाले दरवाज़े को ढीला करता है।", "stomach", "reflux,warn", "DARWAAZA DHEELA"),
    O("Kai logon mein *teekhi mirch, khatta achaar, tamaatar ki gravy*, aur chocolate bhi jalan badhaate hain.", "कई लोगों में तीखी मिर्च, खट्टा अचार, टमाटर की ग्रेवी, और चॉकलेट भी जलन बढ़ाते हैं।", "herb", "warn", "TRIGGER FOODS", color="#D9472B"),
    O("Har kisi ke trigger *alag* hote hain. Isliye do hafte ek chhoti diary rakho: kya khaaya, kab jalan hui.", "हर किसी के ट्रिगर अलग होते हैं। इसलिए दो हफ़्ते एक छोटी डायरी रखो: क्या खाया, कब जलन हुई।", "brain", "check", "FOOD DIARY"),
    O("Fix: tala hua khaana *hafte mein ek do baar*, roz nahi.", "फ़िक्स: तला हुआ खाना हफ़्ते में एक दो बार, रोज़ नहीं।", "fat", "good,check", "HAFTE MEIN 1-2"),
    O("Roz ke khaane mein *sabzi, daal, roti, dahi*. Tel kam, aur bhoon kar nahi, pakaa kar.", "रोज़ के खाने में सब्ज़ी, दाल, रोटी, दही। तेल कम, और भून कर नहीं, पका कर।", "herb", "good", "SAADA KHAANA"),

    # 5 BELLY FAT / TIGHT CLOTHES
    CH(5, "PET KI CHARBI", "Galti number paanch. *Badhta pet aur tight belt*.", "ग़लती नंबर पाँच। बढ़ता पेट और टाइट बेल्ट।"),
    O("Research mein saaf dikha hai: *wazan aur pet ki charbi* badhne ke saath, acidity bhi badhti hai.", "रिसर्च में साफ़ दिखा है: वज़न और पेट की चर्बी बढ़ने के साथ, एसिडिटी भी बढ़ती है।", "waist", "warn", "CHARBI = ACIDITY"),
    O("Pet ki charbi, andar se pet ko *dabaati* hai. Jaise koi bhari thaili ko neeche se nichod raha ho.", "पेट की चर्बी, अंदर से पेट को दबाती है। जैसे कोई भरी थैली को नीचे से निचोड़ रहा हो।", "fat", "warn", "ANDAR SE DABAAV"),
    O("Aur *tight jeans ya kas ke belt*, khaane ke baad ye dabaav aur badha dete hain.", "और टाइट जींस या कस के बेल्ट, खाने के बाद ये दबाव और बढ़ा देते हैं।", "waist", "x", "TIGHT BELT"),
    O("Khaane ke turant baad *jhuk kar kaam*, ya pet ke bal exercise, ye bhi acid ko upar dhakelte hain.", "खाने के तुरंत बाद झुक कर काम, या पेट के बल एक्सरसाइज़, ये भी एसिड को ऊपर धकेलते हैं।", "muscle", "warn", "JHUKNA"),
    O("Fix: *thoda wazan kam* karna bhi bahut farak daalta hai. Kai logon mein paanch se das pratishat wazan kam karne se jalan kam hui.", "फ़िक्स: थोड़ा वज़न कम करना भी बहुत फ़र्क़ डालता है। कई लोगों में पाँच से दस प्रतिशत वज़न कम करने से जलन कम हुई।", "scale", "good,check", "THODA WAZAN KAM"),
    O("Khaane ke baad *dheele kapde*, aur bhaari exercise do ghante baad.", "खाने के बाद ढीले कपड़े, और भारी एक्सरसाइज़ दो घंटे बाद।", "dumbbell", "good", "DHEELE KAPDE"),

    # 6 STRESS / SLEEP
    CH(6, "STRESS AUR KAM NEEND", "Galti number chhe. *Stress, aur kam neend*.", "ग़लती नंबर छह। स्ट्रेस, और कम नींद।"),
    O("Tension mein pet mein *gola sa* banta hai? Ye wahm nahi hai.", "टेंशन में पेट में गोला सा बनता है? ये वहम नहीं है।", "stomach", "warn", "PET MEIN GOLA"),
    O("Dimaag aur pet, ek *lambi nerve* se jude hain. Isliye stress seedha pet par asar daalta hai.", "दिमाग़ और पेट, एक लंबी नर्व से जुड़े हैं। इसलिए स्ट्रेस सीधा पेट पर असर डालता है।", "nerve", "", "DIMAAG-PET CONNECTION"),
    O("Stress mein pachan *dheema*, pet ki halki si takleef bhi zyada mehsoos hoti hai, aur hum zyada chai aur junk khaate hain.", "स्ट्रेस में पाचन धीमा, पेट की हल्की सी तकलीफ़ भी ज़्यादा महसूस होती है, और हम ज़्यादा चाय और जंक खाते हैं।", "brain", "warn", "STRESS = JALAN"),
    O("Aur *kam neend* ke baad agle din, pet bhi chidchida rehta hai. Neend aur pet ka seedha rishta hai.", "और कम नींद के बाद अगले दिन, पेट भी चिड़चिड़ा रहता है। नींद और पेट का सीधा रिश्ता है।", "bed", "warn", "KAM NEEND"),
    O("Fix: khaane se pehle *paanch dheemi saans*. Body ko rest aur digest mode mein laao.", "फ़िक्स: खाने से पहले पाँच धीमी साँस। बॉडी को रेस्ट और डाइजेस्ट मोड में लाओ।", "lungs", "good,check", "5 DHEEMI SAANS"),
    O("Roz *saat ghante* neend, aur din mein bees minute walk ya yoga.", "रोज़ सात घंटे नींद, और दिन में बीस मिनट वॉक या योगा।", "bed", "good", "7 GHANTE NEEND"),
    O("Khaane ke baad *vajrasana* mein paanch minute baithna, yoga mein pachan ke liye accha maana gaya hai.", "खाने के बाद वज्रासन में पाँच मिनट बैठना, योगा में पाचन के लिए अच्छा माना गया है।", "muscle", "good", "VAJRASANA"),

    # 7 SMOKING ALCOHOL COLD DRINK
    CH(7, "NASHA AUR COLD DRINK", "Galti number saat. *Cigarette, sharaab aur cold drink*.", "ग़लती नंबर सात। सिगरेट, शराब और कोल्ड ड्रिंक।"),
    O("Khaane ke baad *ek cigarette*, aur weekend par do teen peg. Aur saath mein cold drink.", "खाने के बाद एक सिगरेट, और वीकेंड पर दो तीन पेग। और साथ में कोल्ड ड्रिंक।", "lungs", "warn", "KHAANE KE BAAD SUTTA"),
    O("*Nicotine*, upar wale darwaaze ko dheela karta hai, aur pet ki suraksha parat ko kamzor.", "निकोटीन, ऊपर वाले दरवाज़े को ढीला करता है, और पेट की सुरक्षा परत को कमज़ोर।", "stomach", "reflux,warn", "NICOTINE"),
    O("*Sharaab* seedha pet ki deewaar ko chhedti hai, aur raat ki acidity badhaati hai.", "शराब सीधा पेट की दीवार को छेड़ती है, और रात की एसिडिटी बढ़ाती है।", "glass", "x", "SHARAAB"),
    O("Aur cold drink, soda ki *gas* pet ko phula deti hai. Upar se cheeni aur acid.", "और कोल्ड ड्रिंक, सोडा की गैस पेट को फुला देती है। ऊपर से चीनी और एसिड।", "glass", "warn", "SODA KI GAS"),
    O("Fix: cigarette chhodna, pet ke liye bhi *sabse bada tohfa* hai.", "फ़िक्स: सिगरेट छोड़ना, पेट के लिए भी सबसे बड़ा तोहफ़ा है।", "lungs", "good,check", "CIGARETTE BAND"),
    O("Cold drink ki jagah *nimbu paani bina cheeni*, chhaas, ya saada paani.", "कोल्ड ड्रिंक की जगह नींबू पानी बिना चीनी, छाछ, या सादा पानी।", "glass", "good", "CHHAAS"),

    # 8 SELF MEDICATION
    CH(8, "KHUD SE DAWAI", "Galti number aath. *Khud se dawai, aur warning signs ko ignore karna*.", "ग़लती नंबर आठ। ख़ुद से दवाई, और वॉर्निंग साइन्स को इग्नोर करना।"),
    O("Sar dard, kamar dard, ghutna dard, toh *dard ki goli*. Khaali pet, bina soche.", "सर दर्द, कमर दर्द, घुटना दर्द, तो दर्द की गोली। ख़ाली पेट, बिना सोचे।", "pill", "warn", "DARD KI GOLI"),
    O("Kai dard nivaarak goliyan, pet ki *suraksha parat* ko kamzor karti hain. Baar baar lene se pet mein ghaav, yaani ulcer, ka risk.", "कई दर्द निवारक गोलियाँ, पेट की सुरक्षा परत को कमज़ोर करती हैं। बार बार लेने से पेट में घाव, यानी अल्सर, का रिस्क।", "stomach", "x", "ULCER RISK"),
    O("Aur kuch log *acidity ki goli* mahinon tak khud se lete rehte hain. Ye bhi bina doctor ke theek nahi.", "और कुछ लोग एसिडिटी की गोली महीनों तक ख़ुद से लेते रहते हैं। ये भी बिना डॉक्टर के ठीक नहीं।", "pill", "warn", "MAHINON TAK GOLI?"),
    O("Kai baar pet mein *H. pylori* naam ka bacteria hota hai, jo jalan aur ulcer deta hai. Iska test aur ilaaj doctor karte hain.", "कई बार पेट में एच पाइलोरी नाम का बैक्टीरिया होता है, जो जलन और अल्सर देता है। इसका टेस्ट और इलाज डॉक्टर करते हैं।", "bacteria", "warn", "H. PYLORI"),
    O("Warning signs: *kaala potty*, khoon ki ulti, nigalne mein dikkat, bina wajah wazan kam. Turant doctor.", "वॉर्निंग साइन्स: काला पॉटी, ख़ून की उल्टी, निगलने में दिक्कत, बिना वजह वज़न कम। तुरंत डॉक्टर।", "heart", "warn", "TURANT DOCTOR"),
    O("Aur *seene ka dard* jo pasina, saans phoolna, ya baayein haath tak jaaye? Use gas samajh ke mat taalo. Ye dil ka dard bhi ho sakta hai.", "और सीने का दर्द जो पसीना, साँस फूलना, या बाएँ हाथ तक जाए? उसे गैस समझ के मत टालो। ये दिल का दर्द भी हो सकता है।", "heart", "warn", "GAS YA DIL?"),
    O("Fix: hafte mein *do baar se zyada* jalan, ya do hafte se lagaataar? Doctor se milo.", "फ़िक्स: हफ़्ते में दो बार से ज़्यादा जलन, या दो हफ़्ते से लगातार? डॉक्टर से मिलो।", "pill", "check", "DOCTOR SE MILO"),

    # PLAN
    B("Ab suno, aaj se *pet ka plan*.", "अब सुनो, आज से पेट का प्लान।", "chapter", n=9, title="PET KA PLAN", kicker="AAJ SE SHURU"),
    O("Ek: subah *gunguna paani*, phir nashta, phir chai.", "एक: सुबह गुनगुना पानी, फिर नाश्ता, फिर चाय।", "glass", "good", "1. PAANI PEHLE"),
    O("Do: *dheere khao*, achchhe se chabao, aadha pet.", "दो: धीरे खाओ, अच्छे से चबाओ, आधा पेट।", "stomach", "good", "2. DHEERE KHAO"),
    O("Teen: tel, mirch, tala hua *kam*. Apne trigger pehchaano.", "तीन: तेल, मिर्च, तला हुआ कम। अपने ट्रिगर पहचानो।", "fat", "x", "3. TEL KAM"),
    O("Chaar: dinner sone se *teen ghante pehle*, phir das minute walk.", "चार: डिनर सोने से तीन घंटे पहले, फिर दस मिनट वॉक।", "clock", "good", "4. JALDI DINNER", time="20:00"),
    O("Paanch: *thoda wazan kam*, aur dheele kapde.", "पाँच: थोड़ा वज़न कम, और ढीले कपड़े।", "waist", "good", "5. WAZAN"),
    O("Chhe: *cigarette, sharaab, cold drink* band ya bahut kam.", "छह: सिगरेट, शराब, कोल्ड ड्रिंक बंद या बहुत कम।", "lungs", "x", "6. NASHA BAND"),
    O("Saat: saat ghante neend, aur khaane se pehle *dheemi saans*.", "सात: सात घंटे नींद, और खाने से पहले धीमी साँस।", "bed", "good", "7. NEEND + SAANS"),
    O("Ayurveda mein khaane ke baad *saunf* chabaana, aur dopahar ke khaane ke saath *chhaas*, pachan ke liye achchha maana gaya hai.", "आयुर्वेद में खाने के बाद सौंफ़ चबाना, और दोपहर के खाने के साथ छाछ, पाचन के लिए अच्छा माना गया है।", "herb", "good", "SAUNF + CHHAAS", herb="seeds", color="#8DB255"),
    O("*Thanda doodh* ya mulethi, kuch logon ko jalan mein aaraam dete hain. Par ye ilaaj nahi, sirf sahara hain.", "ठंडा दूध या मुलेठी, कुछ लोगों को जलन में आराम देते हैं। पर ये इलाज नहीं, सिर्फ़ सहारा हैं।", "glass", "good", "MULETHI", color="#C98B4B"),
    O("Sab ek din mein mat badlo. *Har hafte ek aadat*. Teen hafte mein farak mehsoos karoge.", "सब एक दिन में मत बदलो। हर हफ़्ते एक आदत। तीन हफ़्ते में फ़र्क़ महसूस करोगे।", "stomach", "good", "HAR HAFTE 1 AADAT"),
    O("Ye video *jaankari* ke liye hai. Koi bimari ho, dawai chal rahi ho, ya jalan lagaataar ho, toh doctor ki salah sabse pehle.", "ये वीडियो जानकारी के लिए है। कोई बीमारी हो, दवाई चल रही हो, या जलन लगातार हो, तो डॉक्टर की सलाह सबसे पहले।", "pill", "check", "DOCTOR PEHLE"),
    B("In aath mein se, tum *kaun si galti* sabse zyada karte ho? Comment mein number likho.", "इन आठ में से, तुम कौन सी ग़लती सबसे ज़्यादा करते हो? कमेंट में नंबर लिखो।", "comments"),
    B("Video achchha laga toh *like aur subscribe* karo. Aisi research wali videos ke liye, Leoveda!", "वीडियो अच्छा लगा तो लाइक और सब्सक्राइब करो। ऐसी रिसर्च वाली वीडियोज़ के लिए, लियोवेदा!", "follow"),
]

topic = {"id": "yt_long_acidity_3d", "style": "wide3d", "title": "Acidity Aur Gas | 8 Galtiyan Jo Roz Karte Ho | 3D",
         "slug": "YT_Long_Acidity_3D", "post_caption": "", "hashtags": [], "beats": beats}

if __name__ == "__main__":
    path = "/home/user/topics_viral.json"
    data = json.load(open(path))
    data = [t for t in data if t["id"] != topic["id"]] + [topic]
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
    print("beats:", len(beats), "words:", sum(len(b["say"].split()) for b in beats))
