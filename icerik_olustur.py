"""Ayet, hadis ve dua listesini kaynak dosyalardan uretir (Turkce, Ingilizce, Arapca).
Kullanim: python3 -I icerik_olustur.py <kaynak_klasoru> <cikti.json>
Arapca metinler kaynakta bulunamazsa hata verip durur."""
import json, re, sys
D, OUT = sys.argv[1:3]
def quran(f):
    return {(s['number'], a['numberInSurah']): a['text'] for s in json.load(open(f'{D}/{f}'))['data']['surahs'] for a in s['ayahs']}
AR, TR, EN = quran('q-ar.json'), quran('q-tr.json'), quran('q-en.json')
SURE = {1:'Fâtiha',5:'Mâide',6:"En'âm",8:'Enfâl',11:'Hûd',12:'Yûsuf',15:'Hicr',19:'Meryem',22:'Hac',24:'Nûr',26:'Şuarâ',36:'Yâsîn',37:'Sâffât',38:'Sâd',40:"Mü'min",46:'Ahkâf',48:'Fetih',51:'Zâriyât',52:'Tûr',54:'Kamer',57:'Hadîd',58:'Mücâdele',61:'Saf',62:'Cuma',63:'Münâfikûn',65:'Talâk',68:'Kalem',71:'Nûh',73:'Müzzemmil',74:'Müddessir',76:'İnsân',79:'Nâziât',82:'İnfitâr',84:'İnşikâk',87:"A'lâ",89:'Fecr',91:'Şems',95:'Tîn',96:'Alak',97:'Kadir',107:'Mâûn',108:'Kevser',110:'Nasr',112:'İhlâs',2:'Bakara',3:'Âl-i İmrân',4:'Nisâ',7:"A'râf",9:'Tevbe',10:'Yûnus',13:"Ra'd",14:'İbrâhîm',16:'Nahl',17:'İsrâ',18:'Kehf',20:'Tâhâ',21:'Enbiyâ',23:"Mü'minûn",25:'Furkân',27:'Neml',28:'Kasas',29:'Ankebût',30:'Rûm',31:'Lokmân',33:'Ahzâb',35:'Fâtır',39:'Zümer',41:'Fussilet',42:'Şûrâ',47:'Muhammed',49:'Hucurât',50:'Kâf',53:'Necm',55:'Rahmân',59:'Haşr',60:'Mümtehine',64:'Tegâbün',66:'Tahrîm',67:'Mülk',93:'Duhâ',94:'İnşirâh',99:'Zilzâl',103:'Asr'}
SURE_EN = {1:'Al-Fatihah',2:'Al-Baqarah',3:"Ali 'Imran",4:'An-Nisa',5:"Al-Ma'idah",6:"Al-An'am",7:"Al-A'raf",8:'Al-Anfal',9:'At-Tawbah',10:'Yunus',11:'Hud',12:'Yusuf',13:"Ar-Ra'd",14:'Ibrahim',15:'Al-Hijr',16:'An-Nahl',17:'Al-Isra',18:'Al-Kahf',19:'Maryam',20:'Taha',21:'Al-Anbiya',22:'Al-Hajj',23:"Al-Mu'minun",24:'An-Nur',25:'Al-Furqan',26:"Ash-Shu'ara",27:'An-Naml',28:'Al-Qasas',29:"Al-'Ankabut",30:'Ar-Rum',31:'Luqman',33:'Al-Ahzab',35:'Fatir',36:'Ya-Sin',37:'As-Saffat',38:'Sad',39:'Az-Zumar',40:'Ghafir',41:'Fussilat',42:'Ash-Shura',46:'Al-Ahqaf',47:'Muhammad',48:'Al-Fath',49:'Al-Hujurat',50:'Qaf',51:'Adh-Dhariyat',52:'At-Tur',53:'An-Najm',54:'Al-Qamar',55:'Ar-Rahman',57:'Al-Hadid',58:'Al-Mujadila',59:'Al-Hashr',60:'Al-Mumtahanah',61:'As-Saf',62:"Al-Jumu'ah",63:'Al-Munafiqun',64:'At-Taghabun',65:'At-Talaq',66:'At-Tahrim',67:'Al-Mulk',68:'Al-Qalam',71:'Nuh',73:'Al-Muzzammil',74:'Al-Muddaththir',76:'Al-Insan',79:"An-Nazi'at",82:'Al-Infitar',84:'Al-Inshiqaq',87:"Al-A'la",89:'Al-Fajr',91:'Ash-Shams',93:'Ad-Duhaa',94:'Ash-Sharh',95:'At-Tin',96:"Al-'Alaq",97:'Al-Qadr',99:'Az-Zalzalah',103:"Al-'Asr",107:"Al-Ma'un",108:'Al-Kawthar',110:'An-Nasr',112:'Al-Ikhlas'}
SURE_AR = {1:'الفاتحة',2:'البقرة',3:'آل عمران',4:'النساء',5:'المائدة',6:'الأنعام',7:'الأعراف',8:'الأنفال',9:'التوبة',10:'يونس',11:'هود',12:'يوسف',13:'الرعد',14:'إبراهيم',15:'الحجر',16:'النحل',17:'الإسراء',18:'الكهف',19:'مريم',20:'طه',21:'الأنبياء',22:'الحج',23:'المؤمنون',24:'النور',25:'الفرقان',26:'الشعراء',27:'النمل',28:'القصص',29:'العنكبوت',30:'الروم',31:'لقمان',33:'الأحزاب',35:'فاطر',36:'يس',37:'الصافات',38:'ص',39:'الزمر',40:'غافر',41:'فصلت',42:'الشورى',46:'الأحقاف',47:'محمد',48:'الفتح',49:'الحجرات',50:'ق',51:'الذاريات',52:'الطور',53:'النجم',54:'القمر',55:'الرحمن',57:'الحديد',58:'المجادلة',59:'الحشر',60:'الممتحنة',61:'الصف',62:'الجمعة',63:'المنافقون',64:'التغابن',65:'الطلاق',66:'التحريم',67:'الملك',68:'القلم',71:'نوح',73:'المزمل',74:'المدثر',76:'الإنسان',79:'النازعات',82:'الانفطار',84:'الانشقاق',87:'الأعلى',89:'الفجر',91:'الشمس',93:'الضحى',94:'الشرح',95:'التين',96:'العلق',97:'القدر',99:'الزلزلة',103:'العصر',107:'الماعون',108:'الكوثر',110:'النصر',112:'الإخلاص'}
assert set(SURE) == set(SURE_EN) == set(SURE_AR)
def ref_tr(s, a, b): return f'{SURE[s]} Suresi, {a}' + (f'-{b}' if b != a else '') + '. ayet'
def ref_en(s, a, b): return f'Surah {SURE_EN[s]}, {a}' + (f'–{b}' if b != a else '')
def ref_ar(s, a, b): return f'سورة {SURE_AR[s]}، {a}' + (f'–{b}' if b != a else '')
def aralik(r):
    s, a = r.split(':'); a = a.split('-'); return int(s), int(a[0]), int(a[-1])
def temiz(t):
    t = re.sub(r'\s+', ' ', t).strip()
    if t.count('"') % 2:
        t = t + '"' if re.search(r'e ki: "', t) else t.strip('"').strip()
    for a, b in YAZIM: t = t.replace(a, b)
    return t
# Kaynak dosyadaki yazim ve noktalama hatalari (anlam degismez).
YAZIM = [('Rabbın ', 'Rabbin '), ('Allah dandır', "Allah'tandır"), ('Allah a feryad', "Allah'a feryad"), ("Resullulah'da", "Resulullah'ta"),
         ("o (Kur'ân)nu", "onu (Kur'ân'ı)"), ("O 'na", "O'na"), ('De ki; O', 'De ki: O')]
def birlestir(l):
    """Art arda gelen ayet meallerini birlestirir; virgulden sonraki buyuk harfi kucultur, sondaki virgulu noktalar."""
    t = re.sub(r'(, )([KVO])(?=\w* )', lambda m: m[1] + m[2].lower(), ' '.join(l)) if len(l) > 1 else l[0]
    t = t.replace('değildir Doğurmadı', 'değildir). Doğurmadı').replace("doğurulmadı O'na", "doğurulmadı. O'na")
    return re.sub(r',$', '.', t)
def temiz_en(t):
    return re.sub(r'\s+', ' ', t).strip()
def birlestir_en(l):
    """Ingilizce ayet meallerini birlestirir; dengesiz tirnaklari ve eksik son noktalamayi duzeltir."""
    t = ' '.join(l)
    # Remove stray space inside a quoted segment right before a closing quote (41:30).
    t = t.replace('"Our Lord is Allah "', '"Our Lord is Allah"')
    t = re.sub(r'\'\s+"$', "'", t)
    if t.count('"') % 2:
        if t.endswith('"') and t.count('"') == 1:
            t = t[:-1].rstrip()
        else:
            t = t + '"'
    t = re.sub(r'\s*[-,;:]\s*$', '.', t)
    if not re.search(r'[.!?]["\')]?$', t):
        t = t + '.'
    t = t.replace('.""', '."')
    if t.endswith('"') and not re.search(r'[.!?]"$', t):
        t = t[:-1].rstrip() + '."'
    return t

AYET = """2:45 2:152 2:153 2:186 2:261 3:92 3:139 4:86 7:56 9:51 10:62 13:28 14:7 16:90 16:97 16:128 18:46 20:46
25:63 28:77 29:69 30:21 31:17 31:18 33:41 35:15 39:53 41:34 42:43 47:7 49:10 49:13 50:16 53:39 55:60 59:18 64:11 67:2
93:3 93:5 94:5-6 99:7 103:1-3
1:5 2:110 2:155 2:156 2:163 2:195 2:215 2:245 2:263 2:269 2:277 2:281 3:26 3:31 3:104 3:133 3:160 3:173 3:185 3:200
4:40 4:58 4:79 4:110 5:8 5:100 6:17 6:120 6:160 6:162 7:31 7:55 7:199 7:204 7:205 8:2 8:29 9:71 9:119 9:128 10:57
10:107 11:6 11:90 11:114 11:115 11:123 12:87 14:24 14:34 15:49 15:56 15:98-99 16:18 16:53 16:96 16:125 17:9 17:36
17:37 17:70 17:81 17:82 17:84 18:30 18:110 19:96 20:14 21:35 21:47 21:107 22:77 23:1-2 24:52 25:58 25:70 28:56 29:2
29:45 29:57 29:60 30:60 31:22 33:3 33:21 33:43 33:56 33:70-71 35:2 35:5 36:82 38:29 39:9 39:10 39:36 40:19 40:55 41:30
41:46 42:19 42:25 42:36 47:24 48:4 49:6 50:18 51:50 51:55 51:56 52:48 54:49 55:26-27 57:21 58:11 59:19 59:21 59:22
59:24 61:2 62:9 62:10 63:9 64:1 64:16 65:7 67:13 67:15 68:4 73:8 73:9 74:38 76:8-9 79:40-41 82:6 84:6 87:14-15
87:16-17 89:27-30 91:9-10 93:9-11 94:7-8 95:4 96:1-5 97:1-3 99:8 107:1-3 108:1-2 110:1-3 112:1-4""".split()
ayetler = []
for r in AYET:
    s, a, b = aralik(r)
    ayetler.append(dict(
        arapca=' '.join(AR[s, i].replace('۞','').strip() for i in range(a, b+1)),
        turkce=birlestir([temiz(TR[s, i]) for i in range(a, b+1)]),
        ingilizce=birlestir_en([temiz_en(EN[s, i]) for i in range(a, b+1)]),
        kaynak=ref_tr(s, a, b),
        kaynak_en=ref_en(s, a, b),
        kaynak_ar=ref_ar(s, a, b),
    ))

# --- hadis kaynaklari ---
KITAP = {
    'B': ('bukhari', 'Buhârî', 'Sahih al-Bukhari', 'صحيح البخاري', 'hadithnumber'),
    'M': ('muslim', 'Müslim', 'Sahih Muslim', 'صحيح مسلم', 'arabicnumber'),
    'T': ('tirmidhi', 'Tirmizî', "Jami' at-Tirmidhi", 'سنن الترمذي', 'hadithnumber'),
    'D': ('abudawud', 'Ebû Dâvûd', 'Sunan Abi Dawud', 'سنن أبي داود', 'hadithnumber'),
    'I': ('ibnmajah', 'İbn Mâce', 'Sunan Ibn Majah', 'سنن ابن ماجه', 'hadithnumber'),
}
H = {k: json.load(open(f'{D}/ara-{v[0]}.json'))['hadiths'] for k, v in KITAP.items()}
HARF = re.compile(r'[\u0621-\u063a\u0641-\u064a\u0671]')
def sade(t):
    """Harfleri ve asil metindeki konumlarini dondurur (hareke ve noktalama atilir)."""
    p = [(m.group(), m.start()) for m in HARF.finditer(t)]
    return ''.join({'ى':'ي','أ':'ا','إ':'ا','آ':'ا'}.get(c, c) for c, _ in p), [i for _, i in p]
def kaynaktan(kod, parca):
    k, no = kod[0], int(kod[1:]); ad, tr, en, ar, alan = KITAP[k]
    arama = sade(parca)[0]
    for h in H[k]:
        if h.get(alan) is None or int(float(h[alan])) != no: continue
        harf, yer = sade(h['text']); i = harf.find(arama)
        if i < 0: continue
        son = yer[i+len(arama)-1] + 1
        while son < len(h['text']) and '\u064b' <= h['text'][son] <= '\u0652': son += 1
        t = re.sub(r'[\u200e\u200f"]', '', h['text'][yer[i]:son])
        t = re.sub(r'\s+([.،])', r'\1', re.sub(r'\s+', ' ', t)).strip()
        return t.replace('ىَّ', 'يَّ').replace('شَىْء', 'شَيْء').replace('ىَ ', 'يَ '), f'{tr}, {no}', f'{en}, {no}', f'{ar}, {no}'
    sys.exit(f'KAYNAKTA YOK: {kod} {parca}')

HADIS = [
('B10','المسلم من سلم المسلمون من لسانه ويده','Müslüman, dilinden ve elinden Müslümanların güvende olduğu kimsedir.','A Muslim is the one from whose tongue and hand the Muslims are safe.'),
('B13','لا يؤمن أحدكم حتى يحب لأخيه ما يحب لنفسه','Hiçbiriniz, kendisi için sevdiğini kardeşi için de sevmedikçe (gerçek anlamda) iman etmiş olmaz.','None of you truly believes until he loves for his brother what he loves for himself.'),
('B69','يسروا ولا تعسروا وبشروا ولا تنفروا','Kolaylaştırın, zorlaştırmayın; müjdeleyin, nefret ettirmeyin.','Make things easy and do not make them difficult; give glad tidings and do not drive people away.'),
('B6018','ومن كان يؤمن بالله واليوم الآخر فليقل خيرا أو ليصمت','Allah’a ve ahiret gününe iman eden kimse ya hayır söylesin ya da sussun.','Whoever believes in Allah and the Last Day should speak good or remain silent.'),
('B6114','ليس الشديد بالصرعة إنما الشديد الذي يملك نفسه عند الغضب','Güçlü kimse, güreşte rakibini yenen değildir. Asıl güçlü, öfkelendiğinde kendine hâkim olandır.','The strong person is not the one who overcomes others in wrestling; rather, the strong person is the one who controls himself when angry.'),
('B6021','كل معروف صدقة','Her iyilik bir sadakadır.','Every good deed is charity.'),
('B5027','خيركم من تعلم القرآن وعلمه','Sizin en hayırlınız, Kur’an’ı öğrenen ve öğretendir.','The best of you are those who learn the Qur’an and teach it.'),
('B6464','وأن أحب الأعمال أدومها إلى الله وإن قل','Allah’a en sevimli olan amel, az da olsa devamlı olanıdır.','The most beloved deeds to Allah are those that are most consistent, even if they are small.'),
('B6412','نعمتان مغبون فيهما كثير من الناس الصحة والفراغ','İki nimet vardır ki insanların çoğu bunların değerini bilmez: sağlık ve boş vakit.','There are two blessings which many people lose out on: good health and free time.'),
('B6416','كن في الدنيا كأنك غريب أو عابر سبيل','Dünyada bir garip, hatta bir yolcu gibi ol.','Be in this world as though you were a stranger or a traveler passing through.'),
('B7376','لا يرحم الله من لا يرحم الناس','İnsanlara merhamet etmeyene Allah da merhamet etmez.','Allah will not show mercy to the one who does not show mercy to people.'),
('B6029','إن من أخيركم أحسنكم خلقا','Ahlâkı en güzel olanınız, en hayırlılarınızdandır.','Indeed, among the best of you are those with the best character.'),
('B6094','إن الصدق يهدي إلى البر وإن البر يهدي إلى الجنة','Doğruluk iyiliğe götürür, iyilik de cennete götürür.','Truthfulness leads to righteousness, and righteousness leads to Paradise.'),
('B2442','ومن كان في حاجة أخيه كان الله في حاجته','Kim kardeşinin ihtiyacını giderirse Allah da onun ihtiyacını giderir.','Whoever fulfills the need of his brother, Allah will fulfill his need.'),
('B6011','ترى المؤمنين في تراحمهم وتوادهم وتعاطفهم كمثل الجسد إذا اشتكى عضوا تداعى له سائر جسده بالسهر والحمى','Müminleri birbirlerine merhamet, sevgi ve şefkatte tek bir beden gibi görürsün. Bir organ rahatsızlanınca bütün beden uykusuzluk ve ateşle ona ortak olur.','You see the believers in their mutual mercy, love, and compassion like a single body: when one limb aches, the rest of the body responds to it with sleeplessness and fever.'),
('B481','إن المؤمن للمؤمن كالبنيان يشد بعضه بعضا','Mümin mümin için, parçaları birbirini sımsıkı tutan bir bina gibidir.','The believer to another believer is like a building whose parts reinforce one another.'),
('B5986','من أحب أن يبسط له في رزقه وينسأ له في أثره فليصل رحمه','Rızkının genişletilmesini ve ömrünün uzatılmasını isteyen, akrabalık bağını gözetsin.','Whoever wishes to have his provision expanded and his lifespan extended should maintain ties of kinship.'),
('B6406','كلمتان خفيفتان على اللسان ثقيلتان في الميزان حبيبتان إلى الرحمن سبحان الله العظيم سبحان الله وبحمده','Dile hafif, mizanda ağır, Rahmân’a sevimli iki söz vardır: Sübhânallâhi’l-azîm, sübhânallâhi ve bihamdihî.','There are two phrases that are light on the tongue, heavy on the scale, and beloved to the Most Merciful: SubhanAllahi al-Azim, SubhanAllahi wa bihamdihi.'),
('B1469','ومن يتصبر يصبره الله وما أعطي أحد عطاء خيرا وأوسع من الصبر','Kim sabretmeye çalışırsa Allah ona sabır verir. Hiç kimseye sabırdan daha hayırlı ve daha geniş bir nimet verilmemiştir.','Whoever strives to be patient, Allah will grant him patience. No one is given a gift better and more encompassing than patience.'),
('B6446','ليس الغنى عن كثرة العرض ولكن الغنى غنى النفس','Zenginlik mal çokluğu değildir; asıl zenginlik gönül zenginliğidir.','True wealth is not in having many possessions, but rather true wealth is richness of the soul.'),
('B6116','لا تغضب','Kendisinden öğüt isteyen kişiye şöyle buyurdu: “Öfkelenme!”','He said to a man who asked him for advice: "Do not get angry."'),
('B2989','والكلمة الطيبة صدقة','Güzel söz sadakadır.','A good word is charity.'),
('B3461','بلغوا عني ولو آية','Benden bir ayet bile olsa (başkalarına) ulaştırın.','Convey from me, even if it is just one verse.'),
('B1417','اتقوا النار ولو بشق تمرة','Yarım hurma (sadaka vermek) ile de olsa ateşten korunun.','Protect yourself from the Fire, even with half a date given in charity.'),
('M2699','ومن سلك طريقا يلتمس فيه علما سهل الله له به طريقا إلى الجنة','Kim ilim öğrenmek için bir yola girerse Allah ona cennete giden yolu kolaylaştırır.','Whoever follows a path in pursuit of knowledge, Allah will make easy for him a path to Paradise.'),
('M2564','إن الله لا ينظر إلى صوركم وأموالكم ولكن ينظر إلى قلوبكم وأعمالكم','Allah sizin görünüşünüze ve mallarınıza bakmaz; kalplerinize ve amellerinize bakar.','Indeed, Allah does not look at your appearances or your wealth, but He looks at your hearts and your deeds.'),
('M2588','ما نقصت صدقة من مال وما زاد الله عبدا بعفو إلا عزا وما تواضع أحد لله إلا رفعه الله','Sadaka malı eksiltmez. Allah, affeden kulunun ancak şerefini artırır. Kim Allah için alçak gönüllü olursa Allah onu yükseltir.','Charity never decreases wealth; Allah only increases a servant who forgives in honor; and no one humbles himself for the sake of Allah except that Allah elevates him.'),
('M2626','لا تحقرن من المعروف شيئا ولو أن تلقى أخاك بوجه طلق','Kardeşini güler yüzle karşılamak bile olsa hiçbir iyiliği küçümseme.','Do not belittle any good deed, even if it is just meeting your brother with a cheerful face.'),
('M2553','البر حسن الخلق والإثم ما حاك في صدرك وكرهت أن يطلع عليه الناس','İyilik güzel ahlâktır. Günah ise içini rahatsız eden ve insanların bilmesini istemediğin şeydir.','Righteousness is good character, and sin is what wavers in your chest and you dislike that people should know about it.'),
('M2999','عجبا لأمر المؤمن إن أمره كله خير وليس ذاك لأحد إلا للمؤمن إن أصابته سراء شكر فكان خيرا له وإن أصابته ضراء صبر فكان خيرا له','Müminin hâli ne hoştur! Onun her işi hayırdır ve bu yalnız mümine özgüdür. Sevinince şükreder, bu onun için hayır olur; sıkıntıya düşünce sabreder, bu da onun için hayır olur.','How wondrous is the affair of the believer! All of his affair is good, and that is for no one except the believer: if prosperity reaches him, he is grateful and that is good for him; and if adversity strikes him, he is patient and that is good for him.'),
('M223','الطهور شطر الإيمان','Temizlik imanın yarısıdır.','Cleanliness is half of faith.'),
('M2664','احرص على ما ينفعك واستعن بالله ولا تعجز','Sana faydalı olana gayret et, Allah’tan yardım dile ve acizlik gösterme.','Strive for what benefits you, seek help from Allah, and do not give up.'),
('M54','أولا أدلكم على شىء إذا فعلتموه تحاببتم أفشوا السلام بينكم','Yaptığınızda birbirinizi seveceğiniz bir şeyi size göstereyim mi? Aranızda selamı yayın.','Shall I not guide you to something which, if you do it, you will love one another? Spread peace (salam) among yourselves.'),
('M1893','من دل على خير فله مثل أجر فاعله','Bir hayra yol gösterene, onu yapanın sevabı kadar sevap vardır.','Whoever guides someone to good will have a reward like that of the one who does it.'),
('M2593','إن الله رفيق يحب الرفق','Allah refîktir (kullarına yumuşak davranır), yumuşak davranmayı sever.','Indeed, Allah is gentle and loves gentleness.'),
('M55','الدين النصيحة','Din samimiyettir (nasihattir).','Religion is sincere counsel.'),
('T1924','الراحمون يرحمهم الرحمن ارحموا من في الأرض يرحمكم من في السماء','Merhamet edenlere Rahmân da merhamet eder. Yerdekilere merhamet edin ki göktekiler de size merhamet etsin.','The merciful will be shown mercy by the Most Merciful. Be merciful to those on the earth, and the One in the heavens will have mercy upon you.'),
('B1','إنما الأعمال بالنيات وإنما لكل امرئ ما نوى','Ameller niyetlere göredir. Herkes için ancak niyet ettiği vardır.','Actions are judged by intentions, and every person will have only what he intended.'),
('B9','الحياء شعبة من الإيمان','Hayâ, imandan bir şubedir.','Modesty is a branch of faith.'),
('B6117','الحياء لا يأتي إلا بخير','Hayâ ancak hayır getirir.','Modesty brings nothing except good.'),
('T1954','من لا يشكر الناس لا يشكر الله','İnsanlara teşekkür etmeyen, Allah’a da şükretmez.','Whoever does not thank people does not thank Allah.'),
('B1427','اليد العليا خير من اليد السفلى','Veren el, alan elden üstündür.','The upper hand (that gives) is better than the lower hand (that receives).'),
('B6065','لا تباغضوا ولا تحاسدوا ولا تدابروا وكونوا عباد الله إخوانا','Birbirinize kin tutmayın, haset etmeyin, sırt çevirmeyin. Ey Allah’ın kulları, kardeş olun!','Do not hate one another, do not envy one another, and do not turn your backs on one another. Be brothers, O servants of Allah!'),
('B5143','إياكم والظن فإن الظن أكذب الحديث','Zandan sakının; çünkü zan, sözlerin en yalanıdır.','Beware of suspicion, for suspicion is the most untruthful of speech.'),
('B38','من صام رمضان إيمانا واحتسابا غفر له ما تقدم من ذنبه','Kim inanarak ve karşılığını Allah’tan bekleyerek Ramazan orucunu tutarsa geçmiş günahları bağışlanır.','Whoever fasts Ramadan out of faith and seeking reward will have his past sins forgiven.'),
('B1901','من قام ليلة القدر إيمانا واحتسابا غفر له ما تقدم من ذنبه','Kim inanarak ve karşılığını Allah’tan bekleyerek Kadir gecesini ibadetle geçirirse geçmiş günahları bağışlanır.','Whoever stands in prayer on the Night of Decree (Laylat al-Qadr) out of faith and seeking reward will have his past sins forgiven.'),
('B5641','ما يصيب المسلم من نصب ولا وصب ولا هم ولا حزن ولا أذى ولا غم حتى الشوكة يشاكها إلا كفر الله بها من خطاياه','Müslümanın başına gelen yorgunluk, hastalık, kaygı, üzüntü, eziyet ve keder, hatta kendisine batan bir diken sebebiyle Allah onun günahlarından bir kısmını örter.','No fatigue, illness, anxiety, sorrow, harm, or grief befalls a Muslim—even a thorn that pricks him—except that Allah expiates some of his sins by it.'),
('B5645','من يرد الله به خيرا يصب منه','Allah kimin için hayır dilerse onu sıkıntıyla sınar.','Whoever Allah intends good for, He tests him with hardship.'),
('B71','من يرد الله به خيرا يفقهه في الدين','Allah kimin için hayır dilerse onu dinde anlayış sahibi kılar.','Whoever Allah intends good for, He grants him understanding of the religion.'),
('B2072','ما أكل أحد طعاما قط خيرا من أن يأكل من عمل يده','Hiç kimse, elinin emeğiyle kazandığından daha hayırlı bir yemek yememiştir.','No one has ever eaten a better meal than that which he earned by the work of his own hands.'),
('B2320','ما من مسلم يغرس غرسا أو يزرع زرعا فيأكل منه طير أو إنسان أو بهيمة إلا كان له به صدقة','Bir Müslüman ağaç diker ya da ekin eker de ondan bir kuş, insan veya hayvan yerse bu onun için sadaka olur.','There is no Muslim who plants a tree or sows a crop, and a bird, person, or animal eats from it, except that it is charity for him.'),
('B2076','رحم الله رجلا سمحا إذا باع وإذا اشترى وإذا اقتضى','Satarken, alırken ve alacağını isterken kolaylık gösteren kimseye Allah rahmet etsin.','May Allah have mercy on a person who is generous and easygoing when he sells, when he buys, and when he asks for what is due to him.'),
('B2443','انصر أخاك ظالما أو مظلوما','Kardeşine zalim de olsa mazlum da olsa yardım et. (Zalime yardım, onu zulümden alıkoymaktır.)','Help your brother, whether he is an oppressor or oppressed. (Helping the oppressor is stopping him from oppression.)'),
('B2447','الظلم ظلمات يوم القيامة','Zulüm, kıyamet gününde karanlıklardır.','Oppression will be darkness on the Day of Resurrection.'),
('B2448','اتق دعوة المظلوم فإنها ليس بينها وبين الله حجاب','Mazlumun bedduasından sakın; çünkü onunla Allah arasında perde yoktur.','Fear the supplication of the oppressed, for there is no veil between it and Allah.'),
('B893','كلكم راع وكلكم مسئول عن رعيته','Hepiniz çobansınız ve hepiniz gözetiminizdekilerden sorumlusunuz.','Each of you is a shepherd, and each of you is responsible for those under his care.'),
('B6015','ما زال جبريل يوصيني بالجار حتى ظننت أنه سيورثه','Cebrâil bana komşu hakkında o kadar çok tavsiyede bulundu ki komşuyu komşuya mirasçı kılacak sandım.','Gabriel kept advising me about the neighbor until I thought he would make him an heir.'),
('B5991','ليس الواصل بالمكافئ ولكن الواصل الذي إذا قطعت رحمه وصلها','Akrabalık bağını gözeten, iyiliğe karşılık veren değil, kendisiyle bağ kesildiğinde bile onu sürdürendir.','The one who truly maintains ties of kinship is not the one who merely reciprocates, but the one who keeps them even when they are cut off.'),
('B5984','لا يدخل الجنة قاطع','Akrabalık bağını koparan cennete giremez.','The one who severs ties of kinship will not enter Paradise.'),
('B6056','لا يدخل الجنة قتات','Söz taşıyan cennete giremez.','A talebearer (one who spreads gossip to cause discord) will not enter Paradise.'),
('B5304','أنا وكافل اليتيم في الجنة هكذا','Ben ve yetimi gözeten kimse cennette şöyle (yan yana) olacağız.','The one who cares for an orphan and I will be in Paradise like this (side by side).'),
('B5353','الساعي على الأرملة والمسكين كالمجاهد في سبيل الله','Dul kadınların ve yoksulların yardımına koşan, Allah yolunda cihat eden gibidir.','The one who strives to support the widow and the poor is like the one who struggles in the path of Allah.'),
('B5997','من لا يرحم لا يرحم','Merhamet etmeyene merhamet edilmez.','Whoever does not show mercy will not be shown mercy.'),
('M2594','إن الرفق لا يكون في شىء إلا زانه ولا ينزع من شىء إلا شانه','Yumuşaklık, bulunduğu her şeyi güzelleştirir; çekilip alındığı her şeyi çirkinleştirir.','Gentleness is never in anything except that it adorns it, and it is never removed from anything except that it mars it.'),
('B1426','خير الصدقة ما كان عن ظهر غنى','Sadakanın hayırlısı, ihtiyaç fazlasından verilendir.','The best charity is that which is given from surplus.'),
('M482','أقرب ما يكون العبد من ربه وهو ساجد فأكثروا الدعاء','Kulun Rabbine en yakın olduğu an, secde hâlidir. Öyleyse (secdede) çok dua edin.','The closest a servant comes to his Lord is when he is prostrating, so increase your supplication.'),
('M2963','انظروا إلى من أسفل منكم ولا تنظروا إلى من هو فوقكم','(Dünya nimetlerinde) sizden aşağıda olana bakın, üstünüzde olana bakmayın.','Look at those who are below you (in worldly matters) and do not look at those who are above you.'),
('M1054','قد أفلح من أسلم ورزق كفافا وقنعه الله بما آتاه','Müslüman olan, kendisine yetecek kadar rızık verilen ve Allah’ın verdiğine kanaat eden kimse kurtuluşa ermiştir.','He has truly succeeded who submits to Allah, is provided with sufficient sustenance, and is made content by Allah with what He has given him.'),
('M1631','إذا مات الإنسان انقطع عنه عمله إلا من ثلاثة إلا من صدقة جارية أو علم ينتفع به أو ولد صالح يدعو له','İnsan ölünce ameli kesilir; şu üçü hariç: kalıcı sadaka, faydalanılan ilim ve kendisine dua eden hayırlı evlat.','When a person dies, his deeds come to an end except for three: ongoing charity, beneficial knowledge, or a righteous child who prays for him.'),
('M101','من غشنا فليس منا','Bizi aldatan bizden değildir.','Whoever deceives us is not one of us.'),
('M91','إن الله جميل يحب الجمال','Allah güzeldir, güzelliği sever.','Indeed, Allah is beautiful and loves beauty.'),
('M91','لا يدخل الجنة من كان في قلبه مثقال ذرة من كبر','Kalbinde zerre kadar kibir bulunan cennete giremez.','No one who has even an atom’s weight of arrogance in his heart will enter Paradise.'),
('M38','قل آمنت بالله فاستقم','“Allah’a iman ettim” de, sonra dosdoğru ol.','Say, "I believe in Allah," and then remain steadfast.'),
('M671','أحب البلاد إلى الله مساجدها','Allah’a en sevimli yerler mescitlerdir.','The most beloved places to Allah are His mosques.'),
('M408','من صلى على واحدة صلى الله عليه عشرا','Bana bir kez salavat getirene Allah on kez rahmet eder.','Whoever sends blessings upon me once, Allah will send blessings upon him tenfold.'),
('B645','صلاة الجماعة تفضل صلاة الفذ بسبع وعشرين درجة','Cemaatle kılınan namaz, tek başına kılınan namazdan yirmi yedi derece üstündür.','Prayer offered in congregation is twenty-seven degrees superior to prayer offered alone.'),
('M725','ركعتا الفجر خير من الدنيا وما فيها','Sabah namazının iki rekât sünneti, dünyadan ve içindekilerden daha hayırlıdır.','The two units of prayer before Fajr are better than the world and all that it contains.'),
('B574','من صلى البردين دخل الجنة','İki serin vaktin (sabah ve ikindi) namazını kılan cennete girer.','Whoever prays the two cool prayers (Fajr and Asr) will enter Paradise.'),
('B1773','العمرة إلى العمرة كفارة لما بينهما والحج المبرور ليس له جزاء إلا الجنة','Bir umre, diğer umreyle arasındaki günahlara kefarettir. Kabul edilmiş haccın karşılığı ise ancak cennettir.','One Umrah to the next is an expiation for what lies between them, and an accepted Hajj has no reward except Paradise.'),
('B1894','الصيام جنة','Oruç bir kalkandır.','Fasting is a shield.'),
('B1923','تسحروا فإن في السحور بركة','Sahur yapın; çünkü sahurda bereket vardır.','Take the pre-dawn meal (suhoor), for indeed there is blessing in it.'),
('B1957','لا يزال الناس بخير ما عجلوا الفطر','İnsanlar iftarda acele ettikleri sürece hayır üzere olurlar.','People will continue to be in goodness as long as they hasten to break the fast.'),
('B1904','للصائم فرحتان يفرحهما إذا أفطر فرح وإذا لقي ربه فرح بصومه','Oruçlunun iki sevinci vardır: İftar edince sevinir, Rabbine kavuşunca da orucuyla sevinir.','The fasting person has two moments of joy: when he breaks his fast he rejoices, and when he meets his Lord he rejoices because of his fasting.'),
('B55','إذا أنفق الرجل على أهله يحتسبها فهو له صدقة','Kişi, sevabını Allah’tan umarak ailesine harcama yaparsa bu onun için sadakadır.','When a person spends on his family seeking reward from Allah, it is charity for him.'),
('B33','آية المنافق ثلاث إذا حدث كذب وإذا وعد أخلف وإذا اؤتمن خان','Münafığın belirtisi üçtür: Konuşunca yalan söyler, söz verince sözünden döner, kendisine güvenilince hainlik eder.','The signs of a hypocrite are three: when he speaks he lies, when he makes a promise he breaks it, and when he is entrusted he betrays the trust.'),
('B6168','المرء مع من أحب','Kişi sevdiğiyle beraberdir.','A person will be with those whom he loves.'),
('B6133','لا يلدغ المؤمن من جحر واحد مرتين','Mümin, aynı delikten iki kez sokulmaz.','A believer is not stung from the same hole twice.'),
('B5534','مثل الجليس الصالح والسوء كحامل المسك ونافخ الكير','İyi arkadaşla kötü arkadaşın misali, misk taşıyanla körük üfleyen gibidir.','The example of a good companion and a bad companion is like that of a seller of musk and a blower of bellows.'),
('B3336','الأرواح جنود مجندة فما تعارف منها ائتلف وما تناكر منها اختلف','Ruhlar bir araya gelmiş topluluklardır. Tanışanlar kaynaşır, tanışmayanlar ayrı düşer.','Souls are like recruited troops: those that recognize each other harmonize, and those that do not differ.'),
('B6340','يستجاب لأحدكم ما لم يعجل','Acele etmediği sürece her birinizin duası kabul edilir.','The supplication of every one of you will be answered as long as he does not grow impatient.'),
('B3194','إن رحمتي غلبت غضبي','Allah şöyle yazmıştır: “Rahmetim gazabıma üstün gelmiştir.”','Allah wrote: "Indeed, My mercy prevails over My wrath."'),
('B7405','أنا عند ظن عبدي بي','Yüce Allah buyurur: “Ben, kulumun beni sandığı gibiyim.”','Allah the Almighty says: "I am as My servant thinks of Me."'),
('B5999','لله أرحم بعباده من هذه بولدها','Allah kullarına, şu annenin çocuğuna olan merhametinden daha merhametlidir.','Allah is more merciful to His servants than this mother is to her child.'),
('B6487','حجبت النار بالشهوات وحجبت الجنة بالمكاره','Cehennem nefsin arzularıyla, cennet ise zorluklarla perdelenmiştir.','The Fire is veiled by desires, and Paradise is veiled by hardships.'),
('B6488','الجنة أقرب إلى أحدكم من شراك نعله والنار مثل ذلك','Cennet her birinize ayakkabısının bağından daha yakındır; cehennem de öyledir.','Paradise is closer to each of you than the strap of his sandal, and the Fire is just as close.'),
('B6514','يتبع الميت ثلاثة فيرجع اثنان ويبقى معه واحد يتبعه أهله وماله وعمله فيرجع أهله وماله ويبقى عمله','Ölüyü üç şey takip eder; ikisi döner, biri kalır. Ailesi, malı ve ameli takip eder; ailesi ve malı döner, ameli kalır.','Three things follow the deceased: two return and one remains. His family, his wealth, and his deeds follow him; his family and wealth return, and his deeds remain.'),
('T2380','ما ملأ آدمي وعاء شرا من بطن','İnsan, midesinden daha kötü bir kap doldurmamıştır.','A human being fills no vessel worse than his stomach.'),
('B5376','سم الله وكل بيمينك وكل مما يليك','Besmele çek, sağ elinle ye ve önünden ye.','Mention the name of Allah, eat with your right hand, and eat from what is closest to you.'),
('T1919','ليس منا من لم يرحم صغيرنا ويوقر كبيرنا','Küçüğümüze merhamet etmeyen, büyüğümüze saygı göstermeyen bizden değildir.','He is not one of us who does not show mercy to our young and respect to our elders.'),
('B6231','يسلم الصغير على الكبير والمار على القاعد والقليل على الكثير','Küçük büyüğe, yürüyen oturana, az olan çok olana selam verir.','The younger should greet the older, the passerby the one sitting, and the small group the large group.'),
('B5373','أطعموا الجائع وعودوا المريض وفكوا العاني','Aç olanı doyurun, hastayı ziyaret edin, esiri kurtarın.','Feed the hungry, visit the sick, and free the captive.'),
('B1240','حق المسلم على المسلم خمس رد السلام وعيادة المريض واتباع الجنائز وإجابة الدعوة وتشميت العاطس','Müslümanın Müslüman üzerindeki hakkı beştir: selamını almak, hastayken ziyaret etmek, cenazesine katılmak, davetine gitmek ve hapşırdığında ona dua etmek.','The rights of a Muslim upon another Muslim are five: returning the greeting of peace, visiting the sick, following funeral processions, accepting invitations, and invoking mercy upon the one who sneezes.'),
('B2442','ومن ستر مسلما ستره الله يوم القيامة','Kim bir Müslümanın ayıbını örterse Allah da kıyamet günü onun ayıbını örter.','Whoever conceals the fault of a Muslim, Allah will conceal his fault on the Day of Resurrection.'),
('M2564','كل المسلم على المسلم حرام دمه وماله وعرضه','Her Müslümanın kanı, malı ve onuru diğer Müslümana dokunulmazdır.','All of a Muslim is inviolable to another Muslim: his blood, his wealth, and his honor.'),
('T1977','ليس المؤمن بالطعان ولا اللعان ولا الفاحش ولا البذيء','Mümin; insanları kötüleyen, lanet eden, çirkin işler yapan ve kaba konuşan biri değildir.','A believer is not one who taunts, curses, acts indecently, or speaks foully.'),
('T1987','اتق الله حيثما كنت وأتبع السيئة الحسنة تمحها وخالق الناس بخلق حسن','Nerede olursan ol Allah’tan sakın. Kötülüğün ardından onu silecek bir iyilik yap ve insanlara güzel ahlâkla davran.','Be mindful of Allah wherever you are; follow up a bad deed with a good deed and it will erase it; and treat people with good character.'),
('T2002','ما شىء أثقل في ميزان المؤمن يوم القيامة من خلق حسن','Kıyamet günü müminin terazisinde güzel ahlâktan daha ağır bir şey yoktur.','Nothing is heavier on the believer’s scale on the Day of Resurrection than good character.'),
('T1162','أكمل المؤمنين إيمانا أحسنهم خلقا','Müminlerin iman bakımından en olgunu, ahlâkı en güzel olanıdır.','The most complete of the believers in faith are those with the best character.'),
('T3895','خيركم خيركم لأهله وأنا خيركم لأهلي','Sizin en hayırlınız, ailesine karşı en hayırlı olandır. Ben de aileme karşı en hayırlı olanınızım.','The best of you are those who are best to their families, and I am the best of you to my family.'),
('T2969','الدعاء هو العبادة','Dua, ibadetin ta kendisidir.','Supplication is worship itself.'),
('T2518','دع ما يريبك إلى ما لا يريبك','Sana şüphe vereni bırak, şüphe vermeyene yönel.','Leave that which makes you doubt for that which does not make you doubt.'),
('T2317','من حسن إسلام المرء تركه ما لا يعنيه','Kişinin kendisini ilgilendirmeyen şeyi bırakması, iyi bir Müslüman oluşundandır.','Part of the perfection of a person’s Islam is leaving alone that which does not concern him.'),
('T2516','احفظ الله يحفظك احفظ الله تجده تجاهك','Allah’ı gözet ki O da seni gözetsin. Allah’ı gözet ki O’nu yanında bulasın.','Be mindful of Allah and He will protect you. Be mindful of Allah and you will find Him before you.'),
('T2499','كل ابن آدم خطاء وخير الخطائين التوابون','Her insan hata yapar. Hata yapanların en hayırlısı tövbe edenlerdir.','Every child of Adam makes mistakes, and the best of those who err are those who repent.'),
('I2340','لا ضرر ولا ضرار','Zarar vermek de zarara zararla karşılık vermek de yoktur.','There should be neither harming nor reciprocating harm.'),
('I2443','أعطوا الأجير أجره قبل أن يجف عرقه','İşçiye ücretini teri kurumadan verin.','Give the worker his wages before his sweat dries.'),
('T2369','المستشار مؤتمن','Kendisine danışılan kişi, güvenilen kişidir.','The one whose counsel is sought is placed in a position of trust.'),
('T2910','من قرأ حرفا من كتاب الله فله به حسنة والحسنة بعشر أمثالها','Kim Allah’ın kitabından bir harf okursa ona bir sevap vardır; her sevap da on katıyla karşılık görür.','Whoever reads a letter from the Book of Allah will have a good deed for it, and each good deed is multiplied tenfold.'),
('M798','الماهر بالقرآن مع السفرة الكرام البررة','Kur’an’ı güzelce okuyan, değerli ve itaatkâr elçi meleklerle beraberdir.','The one who is proficient in reciting the Qur’an will be with the noble and obedient angelic scribes.'),
('M804','اقرءوا القرآن فإنه يأتي يوم القيامة شفيعا لأصحابه','Kur’an okuyun; çünkü o, kıyamet günü kendisini okuyanlara şefaatçi olarak gelir.','Read the Qur’an, for it will come on the Day of Resurrection as an intercessor for its companions.'),
('M2137','أحب الكلام إلى الله أربع سبحان الله والحمد لله ولا إله إلا الله والله أكبر','Allah’a en sevimli sözler dörttür: sübhânallah, elhamdülillah, lâ ilâhe illallah ve Allahu ekber.','The most beloved words to Allah are four: SubhanAllah, Alhamdulillah, La ilaha illallah, and Allahu Akbar.'),
('M2734','إن الله ليرضى عن العبد أن يأكل الأكلة فيحمده عليها أو يشرب الشربة فيحمده عليها','Allah, bir şey yiyince veya içince bundan dolayı kendisine hamdeden kuldan razı olur.','Indeed, Allah is pleased with a servant who eats a meal and praises Him for it, or takes a drink and praises Him for it.'),
('M2699','من نفس عن مؤمن كربة من كرب الدنيا نفس الله عنه كربة من كرب يوم القيامة','Kim bir müminin dünya sıkıntılarından birini giderirse Allah da onun kıyamet günü sıkıntılarından birini giderir.','Whoever relieves a believer of a distress of this world, Allah will relieve him of a distress on the Day of Resurrection.'),
('M2699','والله في عون العبد ما كان العبد في عون أخيه','Kul, kardeşinin yardımında olduğu sürece Allah da kulun yardımındadır.','Allah is in the aid of a servant as long as the servant is in the aid of his brother.'),
('M2699','ومن يسر على معسر يسر الله عليه في الدنيا والآخرة','Kim darda kalana kolaylık gösterirse Allah da ona dünyada ve ahirette kolaylık gösterir.','Whoever eases a difficulty for someone in hardship, Allah will ease things for him in this world and the Hereafter.'),
('B39','إن الدين يسر','Bu din kolaylıktır.','Indeed, the religion is ease.'),
('M91','الكبر بطر الحق وغمط الناس','Kibir, gerçeği kabul etmemek ve insanları küçümsemektir.','Arrogance is rejecting the truth and looking down on people.'),
('B2363','في كل كبد رطبة أجر','Her canlıya yapılan iyilikte sevap vardır.','There is a reward in kindness to every living creature.'),
('B1283','إنما الصبر عند الصدمة الأولى','Asıl sabır, musibetle ilk karşılaşıldığı anda gösterilendir.','True patience is at the first strike of a calamity.'),
('D4344','أفضل الجهاد كلمة عدل عند سلطان جائر','Cihadın en faziletlisi, zalim yöneticinin karşısında söylenen doğru sözdür.','The finest struggle (jihad) is a word of justice spoken before an unjust ruler.'),
('M245','من توضأ فأحسن الوضوء خرجت خطاياه من جسده حتى تخرج من تحت أظفاره','Kim güzelce abdest alırsa günahları, tırnaklarının altına varıncaya kadar bedeninden çıkar.','Whoever performs ablution (wudu) well, his sins leave his body, even from beneath his fingernails.'),
]
hadisler = []
for kod, p, t, en in HADIS:
    a, k_tr, k_en, k_ar = kaynaktan(kod, p)
    hadisler.append(dict(arapca=a, turkce=t, ingilizce=en, kaynak=k_tr, kaynak_en=k_en, kaynak_ar=k_ar))

# Kur'an dualari: (ayet, duanin basladigi kelime, bittigi kelime(haric), Turkce, Ingilizce)
KDUA = [
('2:201',3,None,'Rabbimiz! Bize dünyada da iyilik ver, ahirette de iyilik ver ve bizi ateş azabından koru.','Our Lord, give us good in this world and good in the Hereafter, and protect us from the punishment of the Fire.'),
('2:286',14,48,'Rabbimiz! Unutur ya da yanılırsak bizi sorumlu tutma. Rabbimiz! Bizden öncekilere yüklediğin gibi bize ağır yük yükleme. Rabbimiz! Gücümüzün yetmediğini bize taşıtma. Bizi affet, bizi bağışla, bize merhamet et.','Our Lord, do not impose blame upon us if we forget or err. Our Lord, lay not upon us a burden like that which You laid upon those before us. Our Lord, do not burden us with more than we have the strength to bear. Pardon us, forgive us, and have mercy upon us.'),
('3:8',0,None,'Rabbimiz! Bizi doğru yola ilettikten sonra kalplerimizi eğriltme. Bize katından rahmet bağışla. Şüphesiz sen çok bağışta bulunansın.','Our Lord, let not our hearts deviate after You have guided us, and grant us mercy from Yourself. Indeed, You are the Bestower.'),
('3:16',2,None,'Rabbimiz! Biz iman ettik; günahlarımızı bağışla ve bizi ateş azabından koru.','Our Lord, indeed we have believed, so forgive us our sins and protect us from the punishment of the Fire.'),
('3:147',6,None,'Rabbimiz! Günahlarımızı ve işimizdeki taşkınlıklarımızı bağışla, ayaklarımızı sağlam bastır ve inkâr eden topluluğa karşı bize yardım et.','Our Lord, forgive us our sins and the excess in our affairs, make our feet firm, and grant us victory over the disbelieving people.'),
('3:193',11,None,'Rabbimiz! Günahlarımızı bağışla, kötülüklerimizi ört ve canımızı iyilerle beraber al.','Our Lord, forgive us our sins, remove from us our misdeeds, and cause us to die with the righteous.'),
('7:23',1,None,'Rabbimiz! Biz kendimize zulmettik. Bizi bağışlamaz ve bize merhamet etmezsen elbette kaybedenlerden oluruz.','Our Lord, we have wronged ourselves, and if You do not forgive us and have mercy upon us, we will surely be among the losers.'),
('7:126',11,None,'Rabbimiz! Üzerimize sabır yağdır ve canımızı Müslüman olarak al.','Our Lord, pour upon us patience and let us die in submission (as Muslims).'),
('14:40',0,None,'Rabbim! Beni ve soyumdan gelecekleri namazı dosdoğru kılanlardan eyle. Rabbimiz! Duamı kabul et.','My Lord, make me an establisher of prayer, and from my descendants. Our Lord, accept my supplication.'),
('14:41',0,None,'Rabbimiz! Hesabın görüleceği gün beni, anne babamı ve müminleri bağışla.','Our Lord, forgive me, my parents, and the believers on the Day the account is established.'),
('17:24',7,None,'Rabbim! Onlar beni küçükken nasıl yetiştirdilerse sen de onlara öyle merhamet et.','My Lord, have mercy upon them as they brought me up when I was small.'),
('17:80',1,None,'Rabbim! Gireceğim yere doğrulukla girmemi, çıkacağım yerden doğrulukla çıkmamı sağla. Bana katından yardım edici bir güç ver.','My Lord, cause me to enter a sound entrance and exit a sound exit, and grant me from Yourself a supporting authority.'),
('18:10',6,None,'Rabbimiz! Bize katından bir rahmet ver ve şu işimizde bize doğruyu ve kurtuluşu hazırla.','Our Lord, grant us mercy from Yourself and prepare for us right guidance in our affair.'),
('20:25-26',1,None,'Rabbim! Göğsümü genişlet ve işimi kolaylaştır.','My Lord, expand my chest for me and ease my task.'),
('20:114',16,None,'Rabbim! İlmimi artır.','My Lord, increase me in knowledge.'),
('21:83',5,None,'Başıma bir dert geldi; sen merhametlilerin en merhametlisisin.','Indeed, adversity has touched me, and You are the Most Merciful of the merciful.'),
('21:87',14,None,'Senden başka ilâh yoktur. Seni tenzih ederim. Gerçekten ben zalimlerden oldum.','There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers.'),
('21:89',4,None,'Rabbim! Beni tek başıma bırakma. Sen vârislerin en hayırlısısın.','My Lord, do not leave me alone, and You are the best of inheritors.'),
('23:97-98',1,None,'Rabbim! Şeytanların kışkırtmalarından sana sığınırım. Yanımda bulunmalarından da sana sığınırım Rabbim.','My Lord, I seek refuge in You from the incitements of the devils, and I seek refuge in You, my Lord, lest they be present with me.'),
('23:109',6,None,'Rabbimiz! İman ettik; bizi bağışla, bize merhamet et. Sen merhamet edenlerin en hayırlısısın.','Our Lord, we have believed, so forgive us and have mercy upon us, for You are the best of the merciful.'),
('23:118',1,None,'Rabbim! Bağışla ve merhamet et. Sen merhamet edenlerin en hayırlısısın.','My Lord, forgive and have mercy, for You are the best of the merciful.'),
('25:74',2,None,'Rabbimiz! Bize gözümüzün aydınlığı olacak eşler ve çocuklar bağışla ve bizi takvâ sahiplerine önder eyle.','Our Lord, grant us from among our spouses and offspring comfort to our eyes, and make us an example for the righteous.'),
('27:19',5,None,'Rabbim! Bana ve anne babama verdiğin nimete şükretmemi ve razı olacağın iyi işler yapmamı nasip et. Rahmetinle beni salih kullarının arasına kat.','My Lord, enable me to be grateful for Your favor which You have bestowed upon me and my parents, and to do righteous deeds that please You; and admit me by Your mercy among Your righteous servants.'),
('28:24',7,None,'Rabbim! Bana indireceğin her hayra muhtacım.','My Lord, indeed I am in need of whatever good You would send down to me.'),
('59:10',5,None,'Rabbimiz! Bizi ve bizden önce iman etmiş kardeşlerimizi bağışla. Kalplerimizde iman edenlere karşı kin bırakma. Rabbimiz! Sen çok şefkatli, çok merhametlisin.','Our Lord, forgive us and our brothers who preceded us in faith, and put no resentment in our hearts toward those who have believed. Our Lord, indeed You are Kind and Merciful.'),
('60:4',46,None,'Rabbimiz! Yalnız sana dayandık, yalnız sana yöneldik. Dönüş de ancak sanadır.','Our Lord, upon You we have relied, to You we have returned, and to You is the final destination.'),
('66:8',36,None,'Rabbimiz! Nurumuzu tamamla ve bizi bağışla. Şüphesiz senin her şeye gücün yeter.','Our Lord, perfect for us our light and forgive us. Indeed, You are over all things competent.'),
]
dualar = []
for r, i, j, t, en in KDUA:
    s, a, b = aralik(r)
    kel = ' '.join(AR[s, n].strip() for n in range(a, b+1)).split()[i:j]
    dualar.append(dict(arapca=' '.join(kel), turkce=t, ingilizce=en, kaynak=ref_tr(s, a, b), kaynak_en=ref_en(s, a, b), kaynak_ar=ref_ar(s, a, b)))
# Ayetin icinden parca ile secilen dualar: parca ayette birebir aranir.
KPARCA = [
('1:6-7','اهدنا الصراط المستقيم صراط الذين أنعمت عليهم غير المغضوب عليهم ولا الضالين','Bizi doğru yola ilet; nimet verdiklerinin yoluna, gazaba uğrayanların ve sapanların yoluna değil.','Guide us to the straight path—the path of those upon whom You have bestowed favor, not of those who have evoked Your anger or of those who are astray.'),
('2:127','ربنا تقبل منا إنك أنت السميع العليم','Rabbimiz! Bizden kabul buyur. Şüphesiz sen her şeyi işiten ve bilensin.','Our Lord, accept this from us. Indeed, You are the All-Hearing, the All-Knowing.'),
('2:250','ربنا أفرغ علينا صبرا وثبت أقدامنا وانصرنا على القوم الكافرين','Rabbimiz! Üzerimize sabır yağdır, ayaklarımızı sağlam bastır ve inkâr eden topluluğa karşı bize yardım et.','Our Lord, pour upon us patience, make our feet firm, and grant us victory over the disbelieving people.'),
('3:38','رب هب لي من لدنك ذرية طيبة إنك سميع الدعاء','Rabbim! Bana katından temiz bir nesil bağışla. Şüphesiz sen duayı işitensin.','My Lord, grant me from Yourself a good offspring. Indeed, You are the Hearer of supplication.'),
('3:53','ربنا آمنا بما أنزلت واتبعنا الرسول فاكتبنا مع الشاهدين','Rabbimiz! İndirdiğine iman ettik ve peygambere uyduk. Bizi şahitlik edenlerle beraber yaz.','Our Lord, we have believed in what You revealed and have followed the Messenger, so register us among the witnesses.'),
('3:173','حسبنا الله ونعم الوكيل','Allah bize yeter. O ne güzel vekildir.','Sufficient for us is Allah, and He is the best Disposer of affairs.'),
('3:191','ربنا ما خلقت هذا باطلا سبحانك فقنا عذاب النار','Rabbimiz! Sen bunu boşuna yaratmadın. Seni tenzih ederiz; bizi ateş azabından koru.','Our Lord, You did not create this aimlessly; exalted are You. Protect us from the punishment of the Fire.'),
('3:194','ربنا وآتنا ما وعدتنا على رسلك ولا تخزنا يوم القيامة إنك لا تخلف الميعاد','Rabbimiz! Peygamberlerin aracılığıyla bize vaat ettiklerini ver ve kıyamet günü bizi rezil etme. Şüphesiz sen sözünden dönmezsin.','Our Lord, grant us what You promised us through Your messengers, and do not disgrace us on the Day of Resurrection. Indeed, You do not fail in Your promise.'),
('7:89','ربنا افتح بيننا وبين قومنا بالحق وأنت خير الفاتحين','Rabbimiz! Bizimle kavmimiz arasında hak ile hükmet. Sen hükmedenlerin en hayırlısısın.','Our Lord, decide between us and our people in truth, and You are the best of those who judge.'),
('9:129','حسبي الله لا إله إلا هو عليه توكلت وهو رب العرش العظيم','Allah bana yeter. O’ndan başka ilâh yoktur. Yalnız O’na tevekkül ettim. O, büyük arşın Rabbidir.','Sufficient for me is Allah; there is no deity except Him. On Him I have relied, and He is the Lord of the Great Throne.'),
('10:85-86','ربنا لا تجعلنا فتنة للقوم الظالمين ونجنا برحمتك من القوم الكافرين','Rabbimiz! Bizi zalimler topluluğu için bir imtihan konusu yapma ve rahmetinle bizi inkâr eden topluluktan kurtar.','Our Lord, do not make us a trial for the wrongdoing people, and save us by Your mercy from the disbelieving people.'),
('11:47','رب إني أعوذ بك أن أسألك ما ليس لي به علم وإلا تغفر لي وترحمني أكن من الخاسرين','Rabbim! Hakkında bilgim olmayan şeyi istemekten sana sığınırım. Beni bağışlamaz ve bana merhamet etmezsen kaybedenlerden olurum.','My Lord, I seek refuge in You from asking You for that of which I have no knowledge. Unless You forgive me and have mercy upon me, I will be among the losers.'),
('12:101','أنت وليي في الدنيا والآخرة توفني مسلما وألحقني بالصالحين','Dünyada da ahirette de velim sensin. Canımı Müslüman olarak al ve beni salihlerin arasına kat.','You are my protector in this world and in the Hereafter. Cause me to die in submission (as a Muslim) and join me with the righteous.'),
('23:29','رب أنزلني منزلا مباركا وأنت خير المنزلين','Rabbim! Beni bereketli bir yere indir. Sen konuk edenlerin en hayırlısısın.','My Lord, let me land at a blessed landing place, for You are the best to accommodate.'),
('25:65','ربنا اصرف عنا عذاب جهنم','Rabbimiz! Cehennem azabını bizden uzaklaştır.','Our Lord, avert from us the punishment of Hell.'),
('26:83','رب هب لي حكما وألحقني بالصالحين','Rabbim! Bana hikmet bağışla ve beni salihlerin arasına kat.','My Lord, grant me wisdom and join me with the righteous.'),
('26:87','ولا تخزني يوم يبعثون','(Rabbim!) İnsanların diriltileceği gün beni utandırma.','And do not disgrace me on the Day they are resurrected.'),
('28:16','رب إني ظلمت نفسي فاغفر لي','Rabbim! Ben kendime zulmettim, beni bağışla.','My Lord, indeed I have wronged myself, so forgive me.'),
('28:21','رب نجني من القوم الظالمين','Rabbim! Beni zalimler topluluğundan kurtar.','My Lord, save me from the wrongdoing people.'),
('29:30','رب انصرني على القوم المفسدين','Rabbim! Bozguncular topluluğuna karşı bana yardım et.','My Lord, support me against the corrupting people.'),
('37:100','رب هب لي من الصالحين','Rabbim! Bana salihlerden olacak bir evlat bağışla.','My Lord, grant me a child from among the righteous.'),
('46:15','وأصلح لي في ذريتي إني تبت إليك وإني من المسلمين','(Rabbim!) Soyumdan gelenleri de benim için salih kıl. Ben sana tövbe ettim ve ben Müslümanlardanım.','Make my offspring righteous for me. Indeed, I have repented to You, and indeed, I am of those who submit to You.'),
('60:5','ربنا لا تجعلنا فتنة للذين كفروا واغفر لنا ربنا إنك أنت العزيز الحكيم','Rabbimiz! Bizi inkâr edenler için bir imtihan konusu yapma, bizi bağışla. Rabbimiz! Şüphesiz sen güçlüsün, hikmet sahibisin.','Our Lord, do not make us a trial for those who disbelieve, and forgive us, our Lord. Indeed, You are the Exalted in Might, the Wise.'),
('66:11','رب ابن لي عندك بيتا في الجنة','Rabbim! Bana katında, cennette bir ev yap.','My Lord, build for me near You a house in Paradise.'),
('71:28','رب اغفر لي ولوالدي ولمن دخل بيتي مؤمنا وللمؤمنين والمؤمنات','Rabbim! Beni, anne babamı, evime mümin olarak gireni, bütün mümin erkekleri ve kadınları bağışla.','My Lord, forgive me, my parents, whoever enters my house as a believer, and all believing men and women.'),
]
for r, p, t, en in KPARCA:
    s, a, b = aralik(r); tam = ' '.join(AR[s, n].strip() for n in range(a, b+1))
    harf, yer = sade(tam); i = harf.find(sade(p)[0])
    if i < 0: sys.exit(f'AYETTE YOK: {r} {p}')
    son = yer[i+len(sade(p)[0])-1] + 1
    while son < len(tam) and '\u064b' <= tam[son] <= '\u0670' and not HARF.match(tam[son]): son += 1
    dualar.append(dict(arapca=tam[yer[i]:son], turkce=t, ingilizce=en, kaynak=ref_tr(s, a, b), kaynak_en=ref_en(s, a, b), kaynak_ar=ref_ar(s, a, b)))
HDUA = [
('M2721','اللهم إني أسألك الهدى والتقى والعفاف والغنى','Allah’ım! Senden hidayet, takvâ, iffet ve gönül zenginliği isterim.','O Allah, I ask You for guidance, piety, chastity, and self-sufficiency.'),
('M2720','اللهم أصلح لي ديني الذي هو عصمة أمري وأصلح لي دنياى التي فيها معاشي وأصلح لي آخرتي التي فيها معادي','Allah’ım! İşimin koruyucusu olan dinimi, geçimimin bulunduğu dünyamı ve dönüp varacağım ahiretimi düzelt.','O Allah, set right my religion, which is the safeguard of my affairs; set right my world, in which is my livelihood; and set right my Hereafter, to which is my return.'),
('M2722','اللهم إني أعوذ بك من علم لا ينفع ومن قلب لا يخشع ومن نفس لا تشبع ومن دعوة لا يستجاب لها','Allah’ım! Fayda vermeyen ilimden, ürpermeyen kalpten, doymayan nefisten ve kabul olunmayan duadan sana sığınırım.','O Allah, I seek refuge in You from knowledge that does not benefit, from a heart that is not humble, from a soul that is never satisfied, and from a supplication that is not answered.'),
('M2725','اللهم اهدني وسددني','Allah’ım! Beni doğru yola ilet ve o yolda dosdoğru kıl.','O Allah, guide me and keep me steadfast on the right path.'),
('M2739','اللهم إني أعوذ بك من زوال نعمتك وتحول عافيتك وفجاءة نقمتك وجميع سخطك','Allah’ım! Nimetinin yok olmasından, verdiğin afiyetin bozulmasından, ansızın gelecek cezandan ve her türlü gazabından sana sığınırım.','O Allah, I seek refuge in You from the decline of Your blessings, the change of the well-being You granted, the sudden onset of Your retribution, and all that incurs Your displeasure.'),
('B6369','اللهم إني أعوذ بك من الهم والحزن والعجز والكسل والجبن والبخل وضلع الدين وغلبة الرجال','Allah’ım! Kaygıdan ve üzüntüden, acizlikten ve tembellikten, korkaklıktan ve cimrilikten, borç yükünden ve insanların baskısından sana sığınırım.','O Allah, I seek refuge in You from anxiety and grief, inability and laziness, cowardice and miserliness, the burden of debt, and being overpowered by people.'),
('B6326','اللهم إني ظلمت نفسي ظلما كثيرا ولا يغفر الذنوب إلا أنت فاغفر لي مغفرة من عندك وارحمني إنك أنت الغفور الرحيم','Allah’ım! Ben kendime çok zulmettim. Günahları ancak sen bağışlarsın. Katından bir mağfiretle beni bağışla ve bana merhamet et. Şüphesiz sen çok bağışlayan, çok merhamet edensin.','O Allah, I have greatly wronged myself, and none forgives sins except You. So grant me forgiveness from Yourself and have mercy upon me. Indeed, You are the All-Forgiving, the Most Merciful.'),
('D1522','اللهم أعني على ذكرك وشكرك وحسن عبادتك','Allah’ım! Seni anmak, sana şükretmek ve sana güzelce kulluk etmek için bana yardım et.','O Allah, help me to remember You, to be grateful to You, and to worship You in the best manner.'),
('T3522','ثبت قلبي على دينك','(Ey kalpleri hâlden hâle çeviren!) Kalbimi dinin üzere sabit kıl.','O Turner of the hearts! Keep my heart firm upon Your religion.'),
('T3513','اللهم إنك عفو كريم تحب العفو فاعف عني','Allah’ım! Sen çok affedicisin, cömertsin, affetmeyi seversin; beni affet.','O Allah, You are Pardoning and Generous, and You love to pardon, so pardon me.'),
('I925','اللهم إني أسألك علما نافعا ورزقا طيبا وعملا متقبلا','Allah’ım! Senden faydalı ilim, temiz rızık ve kabul edilmiş amel isterim.','O Allah, I ask You for beneficial knowledge, pure provision, and deeds that are accepted.'),
('D5074','اللهم إني أسألك العافية في الدنيا والآخرة','Allah’ım! Senden dünyada ve ahirette afiyet isterim.','O Allah, I ask You for well-being in this world and in the Hereafter.'),
('D5090','اللهم عافني في بدني اللهم عافني في سمعي اللهم عافني في بصري','Allah’ım! Bedenime afiyet ver. Allah’ım! Kulağıma afiyet ver. Allah’ım! Gözüme afiyet ver.','O Allah, grant me health in my body. O Allah, grant me health in my hearing. O Allah, grant me health in my sight.'),
('M483','اللهم اغفر لي ذنبي كله دقه وجله وأوله وآخره وعلانيته وسره','Allah’ım! Günahlarımın hepsini; küçüğünü büyüğünü, ilkini sonunu, açığını gizlisini bağışla.','O Allah, forgive me all my sins—the small and the great, the first and the last, the open and the secret.'),
('M2696','اللهم اغفر لي وارحمني واهدني وارزقني','Allah’ım! Beni bağışla, bana merhamet et, beni doğru yola ilet ve bana rızık ver.','O Allah, forgive me, have mercy upon me, guide me, and provide for me.'),
('M2655','اللهم مصرف القلوب صرف قلوبنا على طاعتك','Ey kalpleri yönlendiren Allah’ım! Kalplerimizi sana itaate yönelt.','O Allah, Disposer of hearts, turn our hearts toward obedience to You.'),
('T3388','بسم الله الذي لا يضر مع اسمه شىء في الأرض ولا في السماء وهو السميع العليم','Adı anıldığında yerde ve gökte hiçbir şeyin zarar veremeyeceği Allah’ın adıyla. O, her şeyi işiten ve bilendir.','In the name of Allah, with whose name nothing on earth or in heaven can cause harm, and He is the All-Hearing, the All-Knowing.'),
('M2708','أعوذ بكلمات الله التامات من شر ما خلق','Yarattıklarının şerrinden Allah’ın eksiksiz kelimelerine sığınırım.','I seek refuge in the perfect words of Allah from the evil of what He has created.'),
('B6346','لا إله إلا الله العظيم الحليم لا إله إلا الله رب العرش العظيم','Azîm ve Halîm olan Allah’tan başka ilâh yoktur. Büyük arşın Rabbi Allah’tan başka ilâh yoktur.','There is no deity except Allah, the Supreme, the Forbearing. There is no deity except Allah, Lord of the Great Throne.'),
('T3563','اللهم اكفني بحلالك عن حرامك وأغنني بفضلك عمن سواك','Allah’ım! Helâlinle yetindirip beni haramından koru; lütfunla beni senden başkasına muhtaç etme.','O Allah, suffice me with what You have made lawful against what You have made unlawful, and enrich me by Your grace so I have no need of anyone besides You.'),
('D5090','اللهم رحمتك أرجو فلا تكلني إلى نفسي طرفة عين وأصلح لي شأني كله','Allah’ım! Rahmetini umuyorum. Beni göz açıp kapayıncaya kadar bile nefsime bırakma ve her işimi düzelt.','O Allah, it is Your mercy that I hope for; do not leave me in charge of my affairs even for the blink of an eye, and set right all my affairs for me.'),
('T3524','يا حي يا قيوم برحمتك أستغيث','Ey Hayy ve Kayyûm olan! Rahmetinle yardım dilerim.','O Ever-Living, O Sustainer of all existence, in Your mercy I seek relief.'),
('T3391','اللهم بك أصبحنا وبك أمسينا وبك نحيا وبك نموت وإليك','Allah’ım! Seninle sabaha erdik, seninle akşama erdik. Seninle yaşar, seninle ölürüz.','O Allah, by You we enter the morning and by You we enter the evening; by You we live and by You we die.'),
('B6312','الحمد لله الذي أحيانا بعد ما أماتنا وإليه النشور','Bizi öldürdükten (uyuttuktan) sonra dirilten Allah’a hamdolsun. Dönüş O’nadır.','All praise is due to Allah, who gave us life after having caused us to die (sleep), and to Him is the resurrection.'),
('M486','اللهم أعوذ برضاك من سخطك وبمعافاتك من عقوبتك','Allah’ım! Gazabından rızana, cezandan affına sığınırım.','O Allah, I seek refuge in Your pleasure from Your wrath, and in Your pardon from Your punishment.'),
('B832','اللهم إني أعوذ بك من عذاب القبر وأعوذ بك من فتنة المسيح الدجال وأعوذ بك من فتنة المحيا وفتنة الممات','Allah’ım! Kabir azabından, Mesîh Deccâl’in fitnesinden, hayatın ve ölümün fitnesinden sana sığınırım.','O Allah, I seek refuge in You from the punishment of the grave, from the trial of the False Messiah, and from the trials of life and death.'),
('B6316','اللهم اجعل في قلبي نورا وفي بصري نورا وفي سمعي نورا','Allah’ım! Kalbimde bir nur, gözümde bir nur, kulağımda bir nur yarat.','O Allah, place light in my heart, light in my sight, and light in my hearing.'),
('T3599','اللهم انفعني بما علمتني وعلمني ما ينفعني وزدني علما','Allah’ım! Bana öğrettiklerinle beni faydalandır, bana fayda verecek olanı öğret ve ilmimi artır.','O Allah, benefit me with what You have taught me, teach me what will benefit me, and increase me in knowledge.'),
('B6306','اللهم أنت ربي لا إله إلا أنت خلقتني وأنا عبدك وأنا على عهدك ووعدك ما استطعت','Allah’ım! Sen Rabbimsin, senden başka ilâh yoktur. Beni sen yarattın, ben senin kulunum. Gücüm yettiğince sana verdiğim söze bağlıyım.','O Allah, You are my Lord; there is no deity except You. You created me and I am Your servant, and I uphold Your covenant and promise as best I can.'),
('D1529','رضيت بالله ربا وبالإسلام دينا وبمحمد رسولا','Rab olarak Allah’tan, din olarak İslâm’dan, resul olarak Muhammed’den razı oldum.','I am pleased with Allah as my Lord, with Islam as my religion, and with Muhammad as my messenger.'),
('T3426','بسم الله توكلت على الله لا حول ولا قوة إلا بالله','Allah’ın adıyla. Allah’a tevekkül ettim. Güç ve kuvvet ancak Allah’ındır.','In the name of Allah, I place my trust in Allah; there is no power nor strength except through Allah.'),
('M713','اللهم افتح لي أبواب رحمتك','Allah’ım! Bana rahmet kapılarını aç.','O Allah, open for me the gates of Your mercy.'),
('M713','اللهم إني أسألك من فضلك','Allah’ım! Senden lütfunu isterim.','O Allah, I ask You for Your bounty.'),
('M591','اللهم أنت السلام ومنك السلام تباركت ذا الجلال والإكرام','Allah’ım! Sen Selâm’sın, esenlik sendendir. Ey celâl ve ikram sahibi, sen yücesin.','O Allah, You are Peace and from You comes peace; blessed are You, O Possessor of Majesty and Honor.'),
('D792','اللهم إني أسألك الجنة وأعوذ بك من النار','Allah’ım! Senden cenneti isterim, ateşten sana sığınırım.','O Allah, I ask You for Paradise and seek refuge in You from the Fire.'),
('B5743','اللهم رب الناس أذهب الباس اشفه وأنت الشافي لا شفاء إلا شفاؤك','İnsanların Rabbi Allah’ım! Sıkıntıyı gider, ona şifa ver. Şifa veren sensin, senin şifandan başka şifa yoktur.','O Allah, Lord of mankind, remove the affliction and heal him, for You are the Healer; there is no healing except Your healing.'),
('M2726','سبحان الله وبحمده عدد خلقه ورضا نفسه وزنة عرشه ومداد كلماته','Yarattıkları sayısınca, razı olacağı kadar, arşının ağırlığınca ve kelimelerinin mürekkebi kadar Allah’ı hamd ile tesbih ederim.','Glory be to Allah and praise be to Him, to the number of His creation, to the extent of His pleasure, to the weight of His Throne, and to the ink of His words.'),
]
for kod, p, t, en in HDUA:
    a, k_tr, k_en, k_ar = kaynaktan(kod, p if kod != 'T3522' else 'يا مقلب القلوب ' + p)
    dualar.append(dict(
        arapca=a,
        turkce=t.replace('(Ey kalpleri hâlden hâle çeviren!)', 'Ey kalpleri hâlden hâle çeviren!'),
        ingilizce=en,
        kaynak=k_tr,
        kaynak_en=k_en,
        kaynak_ar=k_ar,
    ))

ALANLAR = ('arapca', 'turkce', 'ingilizce', 'kaynak', 'kaynak_en', 'kaynak_ar')
for d in ayetler + hadisler + dualar:
    for alan in ALANLAR:
        assert d.get(alan) and '\ufffd' not in d[alan], (alan, d)
    assert d['turkce'].count('"') % 2 == 0, d
    assert d['ingilizce'].count('"') % 2 == 0, d
for l in (ayetler, hadisler, dualar):
    g = [d['arapca'] for d in l]; assert len(set(g)) == len(g), [x for x in g if g.count(x) > 1]
json.dump(dict(ayetler=ayetler, hadisler=hadisler, dualar=dualar), open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(ayetler), len(hadisler), len(dualar))
