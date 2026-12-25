"""YouTube long (16:9, full 3D): Mardon Mein Baal Jhadna - 8 Asli Wajah."""
import json, re

def B(show, tts, vis="o3d", **p):
    d = {"say": re.sub(r"\*", "", show), "show": show, "tts": tts, "vis": vis}
    d.update(p)
    return d

def O(show, tts, m, fx="", tag=None, **p):
    return B(show, tts, "o3d", m=m, fx=fx, tags=[[tag, 400, 730]] if tag else [], **p)

def CH(n, title, show, tts):
    return B(show, tts, "chapter", n=n, title=title, kicker=f"WAJAH {n}/8")

beats = [
    # INTRO
    O("Nahaane ke baad *kanghi mein baalon ka guchha*. Takiye par baal. Aur aaine mein maatha thoda bada lagne laga.", "नहाने के बाद कंघी में बालों का गुच्छा। तकिए पर बाल। और आईने में माथा थोड़ा बड़ा लगने लगा।", "hair", "warn", "KANGHI MEIN BAAL"),
    O("Bees pachchees ki umar mein hi bahut se ladkon ke *baal patle* hone lagte hain. Aur saath mein tension bhi.", "बीस पच्चीस की उमर में ही बहुत से लड़कों के बाल पतले होने लगते हैं। और साथ में टेंशन भी।", "brain", "warn", "25 MEIN HI?"),
    O("Phir shuru hota hai, *har naya tel, har naya shampoo*. Hazaaron rupaye, aur farak kuch nahi.", "फिर शुरू होता है, हर नया तेल, हर नया शैम्पू। हज़ारों रुपए, और फ़र्क़ कुछ नहीं।", "herb", "x", "HAR NAYA TEL?"),
    O("Kyunki jab tak *asli wajah* nahi pata, tab tak ilaaj bhi andhere mein teer hai.", "क्योंकि जब तक असली वजह नहीं पता, तब तक इलाज भी अँधेरे में तीर है।", "brain", "", "ASLI WAJAH?"),
    O("Aaj dekhenge, mardon mein baal jhadne ki *aath asli wajah*. Har wajah ke peeche ka science.", "आज देखेंगे, मर्दों में बाल झड़ने की आठ असली वजह। हर वजह के पीछे का साइंस।", "hair", "", "8 ASLI WAJAH"),
    O("Aur end mein, ek *baalon ka plan*, jo aaj se shuru kar sakte ho.", "और एंड में, एक बालों का प्लान, जो आज से शुरू कर सकते हो।", "hair", "good", "BAALON KA PLAN"),
    O("Pehle ek achchhi khabar. Roz *pachaas se sau baal* jhadna normal hai. Ye purane baal hain, jinki jagah naye aate hain.", "पहले एक अच्छी ख़बर। रोज़ पचास से सौ बाल झड़ना नॉर्मल है। ये पुराने बाल हैं, जिनकी जगह नए आते हैं।", "hair", "good", "50-100 NORMAL"),
    O("Har baal ek chhoti si *jad*, yaani follicle, se ugta hai. Ye follicle saalon tak baal banata hai, phir aaraam karta hai, phir naya baal.", "हर बाल एक छोटी सी जड़, यानी फ़ॉलिकल, से उगता है। ये फ़ॉलिकल सालों तक बाल बनाता है, फिर आराम करता है, फिर नया बाल।", "hair", "good", "HAIR CYCLE"),
    O("Problem tab hai jab *naye baal patle* aane lagein, ya aana hi band ho jaayein. Ab dekho, aisa kyun hota hai.", "प्रॉब्लम तब है जब नए बाल पतले आने लगें, या आना ही बंद हो जाएँ। अब देखो, ऐसा क्यों होता है।", "hair", "warn", "PATLE BAAL"),

    # 1 GENES DHT
    CH(1, "GENES AUR DHT", "Wajah number ek. *Genes aur DHT hormone*.", "वजह नंबर एक। जीन्स और डी एच टी हॉर्मोन।"),
    O("Mardon mein baal jhadne ki *sabse badi wajah* hai, male pattern baldness. Pehle maathe ke kone, phir sir ke beech mein.", "मर्दों में बाल झड़ने की सबसे बड़ी वजह है, मेल पैटर्न बाल्डनेस। पहले माथे के कोने, फिर सिर के बीच में।", "hair", "warn", "MALE PATTERN"),
    O("Body mein testosterone ka ek hissa, *DHT* naam ke hormone mein badalta hai.", "बॉडी में टेस्टोस्टेरोन का एक हिस्सा, डी एच टी नाम के हॉर्मोन में बदलता है।", "hormone", "", "DHT"),
    O("Jinke genes mein ye likha hai, unke sir ke follicle *DHT ke liye sensitive* hote hain. Dheere dheere follicle sikudte hain.", "जिनके जीन्स में ये लिखा है, उनके सिर के फ़ॉलिकल डी एच टी के लिए सेंसिटिव होते हैं। धीरे धीरे फ़ॉलिकल सिकुड़ते हैं।", "hair", "warn", "FOLLICLE SIKUDNA"),
    O("Har cycle mein baal *patla aur chhota*. Aakhir mein follicle baal banana hi band kar deta hai.", "हर साइकिल में बाल पतला और छोटा। आख़िर में फ़ॉलिकल बाल बनाना ही बंद कर देता है।", "hair", "x", "PATLA, CHHOTA"),
    O("Aur ye sirf *papa ki taraf* se nahi. Maa ki taraf ke genes bhi utna hi role nibhaate hain.", "और ये सिर्फ़ पापा की तरफ़ से नहीं। माँ की तरफ़ के जीन्स भी उतना ही रोल निभाते हैं।", "cells", "", "DONO TARAF KE GENES"),
    O("Achchhi baat: jitna *jaldi* pakdo, utna zyada bachaa sakte ho. Jo follicle abhi zinda hain, unhe bachaana aasaan hai.", "अच्छी बात: जितना जल्दी पकड़ो, उतना ज़्यादा बचा सकते हो। जो फ़ॉलिकल अभी ज़िंदा हैं, उन्हें बचाना आसान है।", "hair", "good", "JALDI PAKDO"),
    O("Fix: *dermatologist*, yaani skin aur baal ke doctor, se milo. Iske liye research wale ilaaj hain, jo doctor tumhari halat dekh kar batayenge.", "फ़िक्स: डर्मेटोलॉजिस्ट, यानी स्किन और बाल के डॉक्टर, से मिलो। इसके लिए रिसर्च वाले इलाज हैं, जो डॉक्टर तुम्हारी हालत देख कर बताएँगे।", "pill", "check", "DERMATOLOGIST"),
    O("Koi bhi hormone wali dawai ya lotion *khud se, internet dekh ke* mat shuru karo. Inke side effects bhi hote hain.", "कोई भी हॉर्मोन वाली दवाई या लोशन ख़ुद से, इंटरनेट देख के मत शुरू करो। इनके साइड इफ़ेक्ट्स भी होते हैं।", "pill", "x", "KHUD SE NAHI"),

    # 2 STRESS
    CH(2, "STRESS", "Wajah number do. *Bhaari stress*.", "वजह नंबर दो। भारी स्ट्रेस।"),
    O("Kisi bimari ke baad, tez bukhaar, operation, naukri ki tension, ya ghar mein koi *bada sadma*.", "किसी बीमारी के बाद, तेज़ बुख़ार, ऑपरेशन, नौकरी की टेंशन, या घर में कोई बड़ा सदमा।", "brain", "warn", "BADA SADMA"),
    O("Aur *do teen mahine baad*, achaanak mutthi bhar baal jhadne lagte hain.", "और दो तीन महीने बाद, अचानक मुट्ठी भर बाल झड़ने लगते हैं।", "hair", "warn", "2-3 MAHINE BAAD"),
    O("Bhaari stress mein bahut se follicle ek saath *aaraam mode* mein chale jaate hain. Aur kuch hafton baad, woh baal ek saath girte hain.", "भारी स्ट्रेस में बहुत से फ़ॉलिकल एक साथ आराम मोड में चले जाते हैं। और कुछ हफ़्तों बाद, वो बाल एक साथ गिरते हैं।", "hair", "warn", "REST MODE"),
    O("Doctor ise *telogen effluvium* kehte hain. Isme poore sir se baal patle hote hain, kisi ek jagah se nahi.", "डॉक्टर इसे टेलोजन एफ़्लुवियम कहते हैं। इसमें पूरे सिर से बाल पतले होते हैं, किसी एक जगह से नहीं।", "hair", "", "TELOGEN EFFLUVIUM"),
    O("Achchhi khabar: wajah hat jaaye, toh ye aksar *chhe se nau mahine* mein khud theek ho jaata hai.", "अच्छी ख़बर: वजह हट जाए, तो ये अक्सर छह से नौ महीने में ख़ुद ठीक हो जाता है।", "hair", "good", "KHUD THEEK"),
    O("Aur *lagaataar stress*, cortisol ko upar rakhta hai, jo baalon ki growth ko dheema kar sakta hai.", "और लगातार स्ट्रेस, कोर्टिसोल को ऊपर रखता है, जो बालों की ग्रोथ को धीमा कर सकता है।", "hormone", "warn", "CORTISOL"),
    O("Fix: roz *dheemi saans*, walk, aur saat ghante neend. Aur baal jhadne ki tension se, stress aur mat badhao.", "फ़िक्स: रोज़ धीमी साँस, वॉक, और सात घंटे नींद। और बाल झड़ने की टेंशन से, स्ट्रेस और मत बढ़ाओ।", "lungs", "good,check", "STRESS KAM"),

    # 3 PROTEIN
    CH(3, "PROTEIN KI KAMI", "Wajah number teen. *Protein ki kami*.", "वजह नंबर तीन। प्रोटीन की कमी।"),
    O("Baal bane hain *keratin* se, aur keratin ek protein hai.", "बाल बने हैं केराटिन से, और केराटिन एक प्रोटीन है।", "hair", "good", "BAAL = PROTEIN"),
    O("Hamari thaali mein zyaadatar *roti aur chawal*. Protein bahut kam.", "हमारी थाली में ज़्यादातर रोटी और चावल। प्रोटीन बहुत कम।", "stomach", "warn", "SIRF ROTI-CHAWAL"),
    O("Body ko protein kam mile, toh woh pehle *dil, muscles aur zaroori kaam* ko deti hai. Baal uski list mein sabse neeche hain.", "बॉडी को प्रोटीन कम मिले, तो वो पहले दिल, मसल्स और ज़रूरी काम को देती है। बाल उसकी लिस्ट में सबसे नीचे हैं।", "muscle", "warn", "BAAL = LAST"),
    O("Nateeja: baal *patle, rookhe*, aur jaldi tootne wale.", "नतीजा: बाल पतले, रूखे, और जल्दी टूटने वाले।", "hair", "x", "ROOKHE BAAL"),
    O("Fix: har meal mein *protein*. Daal, paneer, dahi, chana, rajma, soyabean, ande.", "फ़िक्स: हर मील में प्रोटीन। दाल, पनीर, दही, चना, राजमा, सोयाबीन, अंडे।", "muscle", "good,check", "HAR MEAL PROTEIN"),
    O("Ek aam aadmi ko roz lagbhag *apne wazan ke har kilo par ek gram* protein ka lakshya rakhna achchha hai. Kidney ki problem ho, toh doctor se poochho.", "एक आम आदमी को रोज़ लगभग अपने वज़न के हर किलो पर एक ग्राम प्रोटीन का लक्ष्य रखना अच्छा है। किडनी की प्रॉब्लम हो, तो डॉक्टर से पूछो।", "scale", "check", "1 GRAM / KG"),

    # 4 IRON ZINC VIT
    CH(4, "IRON, ZINC, VITAMIN", "Wajah number chaar. *Iron, zinc, aur vitamins ki kami*.", "वजह नंबर चार। आयरन, ज़िंक, और विटामिन्स की कमी।"),
    O("Follicle body ke *sabse tez kaam karne wale* cells mein se hain. Inhe lagaataar khoon aur poshan chahiye.", "फ़ॉलिकल बॉडी के सबसे तेज़ काम करने वाले सेल्स में से हैं। इन्हें लगातार ख़ून और पोषण चाहिए।", "cells", "good", "TEZ CELLS"),
    O("*Iron* kam, toh follicle tak oxygen kam. Baal jhadne ke saath thakaan aur peela chehra.", "आयरन कम, तो फ़ॉलिकल तक ऑक्सीजन कम। बाल झड़ने के साथ थकान और पीला चेहरा।", "cells", "warn", "IRON KAM"),
    O("*Vitamin D aur B12* ki kami bhi Bharat mein bahut aam hai, aur dono ka rishta baal jhadne se dekha gaya hai.", "विटामिन डी और बी ट्वेल्व की कमी भी भारत में बहुत आम है, और दोनों का रिश्ता बाल झड़ने से देखा गया है।", "pill", "warn", "VIT D + B12"),
    O("Aur *zinc* bhi baalon ki repair mein kaam aata hai.", "और ज़िंक भी बालों की रिपेयर में काम आता है।", "cells", "", "ZINC"),
    O("Par dhyaan do: *zyada* vitamin bhi nuksaan karta hai. Jaise zyada Vitamin A aur selenium se ulta baal jhad sakte hain.", "पर ध्यान दो: ज़्यादा विटामिन भी नुक़सान करता है। जैसे ज़्यादा विटामिन ए और सेलेनियम से उल्टा बाल झड़ सकते हैं।", "pill", "x", "ZYADA BHI NUKSAAN"),
    O("Isliye *hair vitamin ki goliyan* andhaadhundh mat khao.", "इसलिए हेयर विटामिन की गोलियाँ अंधाधुंध मत खाओ।", "pill", "x", "ANDHAADHUNDH NAHI"),
    O("Fix: *hari sabzi, chana, gud, kaddu ke beej, til*, aur dhoop. Aur doctor ki salah se blood test: CBC, ferritin, Vitamin D, B12, thyroid.", "फ़िक्स: हरी सब्ज़ी, चना, गुड़, कद्दू के बीज, तिल, और धूप। और डॉक्टर की सलाह से ब्लड टेस्ट: सी बी सी, फ़ेरिटिन, विटामिन डी, बी ट्वेल्व, थायरॉइड।", "herb", "good,check", "TEST + KHAANA", herb="seeds", color="#8DB255"),

    # 5 CRASH DIET
    CH(5, "CRASH DIET", "Wajah number paanch. *Crash diet aur tezi se wazan kam karna*.", "वजह नंबर पाँच। क्रैश डाइट और तेज़ी से वज़न कम करना।"),
    O("Shaadi aane wali hai, ek mahine mein *das kilo* kam karne hain. Sirf salad, ya din bhar bhookhe.", "शादी आने वाली है, एक महीने में दस किलो कम करने हैं। सिर्फ़ सलाद, या दिन भर भूखे।", "scale", "warn", "1 MAHINE, 10 KILO?"),
    O("Body ko lagta hai, *akaal* pad gaya. Woh zaroori cheezon ko bachaati hai, aur baal band.", "बॉडी को लगता है, अकाल पड़ गया। वो ज़रूरी चीज़ों को बचाती है, और बाल बंद।", "battery", "warn", "", **{"from": 0.8, "to": 0.2, "label": "SURVIVAL MODE"}),
    O("Aur *do teen mahine baad*, wazan toh kam, par baal bhi kam.", "और दो तीन महीने बाद, वज़न तो कम, पर बाल भी कम।", "hair", "x", "WAZAN + BAAL KAM"),
    O("Gym jaane wale kai log, *bina salah ke supplements* aur hormone wale products lete hain. Ye bhi baal jhadne ko tez kar sakte hain.", "जिम जाने वाले कई लोग, बिना सलाह के सप्लीमेंट्स और हॉर्मोन वाले प्रोडक्ट्स लेते हैं। ये भी बाल झड़ने को तेज़ कर सकते हैं।", "dumbbell", "warn", "GALAT SUPPLEMENT"),
    O("Fix: wazan *dheere* kam karo. Mahine mein do se chaar kilo, protein poora rakh kar.", "फ़िक्स: वज़न धीरे कम करो। महीने में दो से चार किलो, प्रोटीन पूरा रख कर।", "scale", "good,check", "DHEERE WAZAN KAM"),
    O("Aur koi bhi powder ya pill, *trainer ke kehne par nahi*, doctor ki salah par.", "और कोई भी पाउडर या पिल, ट्रेनर के कहने पर नहीं, डॉक्टर की सलाह पर।", "pill", "check", "DOCTOR SE POOCHHO"),

    # 6 SCALP
    CH(6, "DANDRUFF AUR SCALP", "Wajah number chhe. *Dandruff aur gandi scalp*.", "वजह नंबर छह। डैंड्रफ़ और गंदी स्कैल्प।"),
    O("Kandhon par *safed parat*, sir mein khujli, aur khujaate khujaate baal tootna.", "कंधों पर सफ़ेद परत, सिर में खुजली, और खुजाते खुजाते बाल टूटना।", "hair", "warn", "DANDRUFF"),
    O("Dandruff mein scalp par ek *fungus* zyada ho jaata hai, aur scalp mein sujan aati hai.", "डैंड्रफ़ में स्कैल्प पर एक फ़ंगस ज़्यादा हो जाता है, और स्कैल्प में सूजन आती है।", "bacteria", "warn", "SCALP FUNGUS"),
    O("Sujan waali scalp par baal *kamzor*, aur zor se khujaane se toot-te bhi hain.", "सूजन वाली स्कैल्प पर बाल कमज़ोर, और ज़ोर से खुजाने से टूटते भी हैं।", "hair", "x", "KAMZOR JAD"),
    O("Aur ek myth: *roz baal dhone* se baal nahi jhadte. Jo baal nahaate waqt girte hain, woh waise bhi girne wale the.", "और एक मिथ: रोज़ बाल धोने से बाल नहीं झड़ते। जो बाल नहाते वक़्त गिरते हैं, वो वैसे भी गिरने वाले थे।", "drop", "good", "MYTH: ROZ DHONA", color="#3B8FD9"),
    O("Ulta, *tel lagaake din bhar* chhodna, aur hafte mein ek baar dhona, dandruff ko badha sakta hai.", "उल्टा, तेल लगाके दिन भर छोड़ना, और हफ़्ते में एक बार धोना, डैंड्रफ़ को बढ़ा सकता है।", "herb", "x", "TEL = DANDRUFF?"),
    O("Fix: hafte mein *do teen baar* halka shampoo. Dandruff zyada ho, toh doctor anti-dandruff shampoo bata sakte hain.", "फ़िक्स: हफ़्ते में दो तीन बार हल्का शैम्पू। डैंड्रफ़ ज़्यादा हो, तो डॉक्टर एंटी-डैंड्रफ़ शैम्पू बता सकते हैं।", "drop", "good,check", "2-3 BAAR SHAMPOO", color="#3B8FD9"),
    O("Aur tel lagaana hai, toh *ek do ghante* pehle lagao, phir dho do.", "और तेल लगाना है, तो एक दो घंटे पहले लगाओ, फिर धो दो।", "herb", "good", "TEL, PHIR DHO DO"),

    # 7 HABITS
    CH(7, "GALAT AADATEIN", "Wajah number saat. *Baalon ke saath galat aadatein*.", "वजह नंबर सात। बालों के साथ ग़लत आदतें।"),
    O("Roz *gel, wax, hair spray*. Garam dryer aur straightener. Aur geele baalon mein zor se kanghi.", "रोज़ जेल, वैक्स, हेयर स्प्रे। गरम ड्रायर और स्ट्रेटनर। और गीले बालों में ज़ोर से कंघी।", "hair", "warn", "GEL + HEAT"),
    O("Geele baal sabse *kamzor* hote hain. Zor se ragadne aur kheenchne se seedhe toot-te hain.", "गीले बाल सबसे कमज़ोर होते हैं। ज़ोर से रगड़ने और खींचने से सीधे टूटते हैं।", "hair", "x", "GEELE BAAL KAMZOR"),
    O("Kas ke baandhne wale styles, jaise *tight ponytail ya man bun*, roz roz jad ko kheenchte hain. Isse bhi baal kam ho sakte hain.", "कस के बाँधने वाले स्टाइल्स, जैसे टाइट पोनीटेल या मैन बन, रोज़ रोज़ जड़ को खींचते हैं। इससे भी बाल कम हो सकते हैं।", "hair", "warn", "TIGHT BUN"),
    O("Aur *cigarette*. Research mein smoking aur jaldi ganjaapan ka rishta dikha hai. Nicotine follicle tak khoon ka bahaav kam karta hai.", "और सिगरेट। रिसर्च में स्मोकिंग और जल्दी गंजापन का रिश्ता दिखा है। निकोटीन फ़ॉलिकल तक ख़ून का बहाव कम करता है।", "lungs", "warn", "SMOKING"),
    O("Myth bust: *topi ya helmet* pehenne se ganjaapan nahi hota. Bas helmet saaf rakho.", "मिथ बस्ट: टोपी या हेलमेट पहनने से गंजापन नहीं होता। बस हेलमेट साफ़ रखो।", "brain", "good", "MYTH: TOPI"),
    O("Fix: geele baalon ko *tolia se halka sukhao*, chaude daante wali kanghi. Heat aur gel kam.", "फ़िक्स: गीले बालों को तौलिए से हल्का सुखाओ, चौड़े दाँते वाली कंघी। हीट और जेल कम।", "hair", "good,check", "HALKE HAATH"),
    O("Aur cigarette band. Baal, dil, phephde, *sabka fayda*.", "और सिगरेट बंद। बाल, दिल, फेफड़े, सबका फ़ायदा।", "lungs", "good", "CIGARETTE BAND"),

    # 8 MEDICAL
    CH(8, "CHHUPI BIMARI", "Wajah number aath. *Chhupi bimari aur dawaiyan*.", "वजह नंबर आठ। छुपी बीमारी और दवाइयाँ।"),
    O("*Thyroid* kam ya zyada, dono mein baal jhadte hain. Saath mein thakaan, wazan mein badlaav.", "थायरॉइड कम या ज़्यादा, दोनों में बाल झड़ते हैं। साथ में थकान, वज़न में बदलाव।", "hormone", "warn", "THYROID"),
    O("Sir par *gol gol khaali dhabbe*? Ye alopecia areata ho sakta hai, jisme body ka immune system follicle par hamla karta hai.", "सिर पर गोल गोल ख़ाली धब्बे? ये एलोपेशिया एरियाटा हो सकता है, जिसमें बॉडी का इम्यून सिस्टम फ़ॉलिकल पर हमला करता है।", "hair", "warn", "GOL DHABBE"),
    O("Kuch dawaiyan bhi baal jhadaati hain. Jaise kuch *BP, depression, aur khoon patla* karne wali dawai.", "कुछ दवाइयाँ भी बाल झड़ाती हैं। जैसे कुछ बीपी, डिप्रेशन, और ख़ून पतला करने वाली दवाई।", "pill", "", "DAWAI KA ASAR"),
    O("Par dawai *khud se band* mat karna. Doctor ko batao, woh dawai badal sakte hain.", "पर दवाई ख़ुद से बंद मत करना। डॉक्टर को बताओ, वो दवाई बदल सकते हैं।", "pill", "x", "KHUD SE BAND NAHI"),
    O("Aur sugar, scalp ka fungal infection, ya koi lambi bimari, ye bhi *baalon par* dikh sakti hain.", "और शुगर, स्कैल्प का फ़ंगल इन्फ़ेक्शन, या कोई लंबी बीमारी, ये भी बालों पर दिख सकती हैं।", "cells", "sugar", "SUGAR + INFECTION"),
    O("Fix: baal *achaanak bahut tezi se* jhad rahe hain, dhabbe ban rahe hain, ya scalp par dard, laali, pus? Der mat karo, doctor se milo.", "फ़िक्स: बाल अचानक बहुत तेज़ी से झड़ रहे हैं, धब्बे बन रहे हैं, या स्कैल्प पर दर्द, लाली, पस? देर मत करो, डॉक्टर से मिलो।", "heart", "check", "DER MAT KARO"),

    # PLAN
    B("Ab suno, aaj se *baalon ka plan*.", "अब सुनो, आज से बालों का प्लान।", "chapter", n=9, title="BAALON KA PLAN", kicker="AAJ SE SHURU"),
    O("Ek: maathe ke kone peeche ja rahe hain? *Jaldi dermatologist*. Jitna jaldi, utna achchha.", "एक: माथे के कोने पीछे जा रहे हैं? जल्दी डर्मेटोलॉजिस्ट। जितना जल्दी, उतना अच्छा।", "hair", "good", "1. JALDI DOCTOR"),
    O("Do: har meal mein *protein*. Daal, paneer, dahi, ande.", "दो: हर मील में प्रोटीन। दाल, पनीर, दही, अंडे।", "muscle", "good", "2. PROTEIN"),
    O("Teen: *hari sabzi, beej*, dhoop. Aur zaroorat ho toh blood test.", "तीन: हरी सब्ज़ी, बीज, धूप। और ज़रूरत हो तो ब्लड टेस्ट।", "herb", "good", "3. IRON + VIT D"),
    O("Chaar: saat ghante neend, aur *stress kam*.", "चार: सात घंटे नींद, और स्ट्रेस कम।", "bed", "good", "4. NEEND"),
    O("Paanch: hafte mein *do teen baar shampoo*, scalp saaf.", "पाँच: हफ़्ते में दो तीन बार शैम्पू, स्कैल्प साफ़।", "drop", "good", "5. SAAF SCALP", color="#3B8FD9"),
    O("Chhe: geele baal *halke haath* se, heat aur gel kam.", "छह: गीले बाल हल्के हाथ से, हीट और जेल कम।", "hair", "good", "6. HALKE HAATH"),
    O("Saat: *cigarette band*, crash diet band.", "सात: सिगरेट बंद, क्रैश डाइट बंद।", "lungs", "x", "7. NO SMOKING"),
    O("Ayurveda mein *aamla* aur *bhringraj* ko baalon ke liye jaana jaata hai. Hafte mein do baar halke tel se scalp ki maalish, khoon ka bahaav badhaati hai aur aaraam deti hai.", "आयुर्वेद में आँवला और भृंगराज को बालों के लिए जाना जाता है। हफ़्ते में दो बार हल्के तेल से स्कैल्प की मालिश, ख़ून का बहाव बढ़ाती है और आराम देती है।", "herb", "good", "AAMLA + MAALISH", color="#7FB069"),
    O("Par yaad rakho: koi bhi tel *genes wale ganjepan* ko rok nahi sakta. Wahan doctor ka ilaaj hi kaam karta hai.", "पर याद रखो: कोई भी तेल जीन्स वाले गंजेपन को रोक नहीं सकता। वहाँ डॉक्टर का इलाज ही काम करता है।", "hair", "check", "TEL = SAHARA"),
    O("Aur sabr rakho. Baal mahine mein lagbhag *ek centimeter* badhte hain. Farak dikhne mein teen se chhe mahine lagte hain.", "और सब्र रखो। बाल महीने में लगभग एक सेंटीमीटर बढ़ते हैं। फ़र्क़ दिखने में तीन से छह महीने लगते हैं।", "clock", "good", "3-6 MAHINE SABR"),
    O("Ye video *jaankari* ke liye hai. Koi bimari ho ya dawai chal rahi ho, toh doctor ki salah sabse pehle.", "ये वीडियो जानकारी के लिए है। कोई बीमारी हो या दवाई चल रही हो, तो डॉक्टर की सलाह सबसे पहले।", "pill", "check", "DOCTOR PEHLE"),
    B("In aath mein se, tumhare *baal kis wajah* se jhad rahe hain? Comment mein number likho.", "इन आठ में से, तुम्हारे बाल किस वजह से झड़ रहे हैं? कमेंट में नंबर लिखो।", "comments"),
    B("Video achchha laga toh *like aur subscribe* karo. Aisi research wali videos ke liye, Leoveda!", "वीडियो अच्छा लगा तो लाइक और सब्सक्राइब करो। ऐसी रिसर्च वाली वीडियोज़ के लिए, लियोवेदा!", "follow"),
]

topic = {"id": "yt_long_hairfall_3d", "style": "wide3d", "title": "Mardon Mein Baal Jhadna | 8 Asli Wajah | 3D",
         "slug": "YT_Long_Hairfall_3D", "post_caption": "", "hashtags": [], "beats": beats}

if __name__ == "__main__":
    path = "/home/user/topics_viral.json"
    data = json.load(open(path))
    data = [t for t in data if t["id"] != topic["id"]] + [topic]
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
    print("beats:", len(beats), "words:", sum(len(b["say"].split()) for b in beats))
