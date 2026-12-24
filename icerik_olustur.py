"""Ayet, hadis ve dua listesini kaynak dosyalardan uretir.
Kullanim: python3 -I icerik_olustur.py <kaynak_klasoru> <cikti.json>
Arapca metinler kaynakta bulunamazsa hata verip durur."""
import json, re, sys
D, OUT = sys.argv[1:3]
def quran(f):
    return {(s['number'], a['numberInSurah']): a['text'] for s in json.load(open(f'{D}/{f}'))['data']['surahs'] for a in s['ayahs']}
AR, TR = quran('q-ar.json'), quran('q-tr.json')
SURE = {1:'Fâtiha',5:'Mâide',6:"En'âm",8:'Enfâl',11:'Hûd',12:'Yûsuf',15:'Hicr',19:'Meryem',22:'Hac',24:'Nûr',26:'Şuarâ',36:'Yâsîn',37:'Sâffât',38:'Sâd',40:"Mü'min",46:'Ahkâf',48:'Fetih',51:'Zâriyât',52:'Tûr',54:'Kamer',57:'Hadîd',58:'Mücâdele',61:'Saf',62:'Cuma',63:'Münâfikûn',65:'Talâk',68:'Kalem',71:'Nûh',73:'Müzzemmil',74:'Müddessir',76:'İnsân',79:'Nâziât',82:'İnfitâr',84:'İnşikâk',87:"A'lâ",89:'Fecr',91:'Şems',95:'Tîn',96:'Alak',97:'Kadir',107:'Mâûn',108:'Kevser',110:'Nasr',112:'İhlâs',2:'Bakara',3:'Âl-i İmrân',4:'Nisâ',7:"A'râf",9:'Tevbe',10:'Yûnus',13:"Ra'd",14:'İbrâhîm',16:'Nahl',17:'İsrâ',18:'Kehf',20:'Tâhâ',21:'Enbiyâ',23:"Mü'minûn",25:'Furkân',27:'Neml',28:'Kasas',29:'Ankebût',30:'Rûm',31:'Lokmân',33:'Ahzâb',35:'Fâtır',39:'Zümer',41:'Fussilet',42:'Şûrâ',47:'Muhammed',49:'Hucurât',50:'Kâf',53:'Necm',55:'Rahmân',59:'Haşr',60:'Mümtehine',64:'Tegâbün',66:'Tahrîm',67:'Mülk',93:'Duhâ',94:'İnşirâh',99:'Zilzâl',103:'Asr'}
def ref(s, a, b): return f'{SURE[s]} Suresi, {a}' + (f'-{b}' if b != a else '') + '. ayet'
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
    ayetler.append(dict(arapca=' '.join(AR[s, i].replace('۞','').strip() for i in range(a, b+1)),
                        turkce=birlestir([temiz(TR[s, i]) for i in range(a, b+1)]), kaynak=ref(s, a, b)))

# --- hadis kaynaklari ---
KITAP = {'B':('bukhari','Buhârî','hadithnumber'),'M':('muslim','Müslim','arabicnumber'),'T':('tirmidhi','Tirmizî','hadithnumber'),
         'D':('abudawud','Ebû Dâvûd','hadithnumber'),'I':('ibnmajah','İbn Mâce','hadithnumber')}
H = {k: json.load(open(f'{D}/ara-{v[0]}.json'))['hadiths'] for k, v in KITAP.items()}
HARF = re.compile(r'[\u0621-\u063a\u0641-\u064a\u0671]')
def sade(t):
    """Harfleri ve asil metindeki konumlarini dondurur (hareke ve noktalama atilir)."""
    p = [(m.group(), m.start()) for m in HARF.finditer(t)]
    return ''.join({'ى':'ي','أ':'ا','إ':'ا','آ':'ا'}.get(c, c) for c, _ in p), [i for _, i in p]
def kaynaktan(kod, parca):
    k, no = kod[0], int(kod[1:]); ad, tr, alan = KITAP[k]
    arama = sade(parca)[0]
    for h in H[k]:
        if h.get(alan) is None or int(float(h[alan])) != no: continue
        harf, yer = sade(h['text']); i = harf.find(arama)
        if i < 0: continue
        son = yer[i+len(arama)-1] + 1
        while son < len(h['text']) and '\u064b' <= h['text'][son] <= '\u0652': son += 1
        t = re.sub(r'[\u200e\u200f"]', '', h['text'][yer[i]:son])
        t = re.sub(r'\s+([.،])', r'\1', re.sub(r'\s+', ' ', t)).strip()
        return t.replace('ىَّ', 'يَّ').replace('شَىْء', 'شَيْء').replace('ىَ ', 'يَ '), f'{tr}, {no}'
    sys.exit(f'KAYNAKTA YOK: {kod} {parca}')

HADIS = [
('B10','المسلم من سلم المسلمون من لسانه ويده','Müslüman, dilinden ve elinden Müslümanların güvende olduğu kimsedir.'),
('B13','لا يؤمن أحدكم حتى يحب لأخيه ما يحب لنفسه','Hiçbiriniz, kendisi için sevdiğini kardeşi için de sevmedikçe (gerçek anlamda) iman etmiş olmaz.'),
('B69','يسروا ولا تعسروا وبشروا ولا تنفروا','Kolaylaştırın, zorlaştırmayın; müjdeleyin, nefret ettirmeyin.'),
('B6018','ومن كان يؤمن بالله واليوم الآخر فليقل خيرا أو ليصمت','Allah’a ve ahiret gününe iman eden kimse ya hayır söylesin ya da sussun.'),
('B6114','ليس الشديد بالصرعة إنما الشديد الذي يملك نفسه عند الغضب','Güçlü kimse, güreşte rakibini yenen değildir. Asıl güçlü, öfkelendiğinde kendine hâkim olandır.'),
('B6021','كل معروف صدقة','Her iyilik bir sadakadır.'),
('B5027','خيركم من تعلم القرآن وعلمه','Sizin en hayırlınız, Kur’an’ı öğrenen ve öğretendir.'),
('B6464','وأن أحب الأعمال أدومها إلى الله وإن قل','Allah’a en sevimli olan amel, az da olsa devamlı olanıdır.'),
('B6412','نعمتان مغبون فيهما كثير من الناس الصحة والفراغ','İki nimet vardır ki insanların çoğu bunların değerini bilmez: sağlık ve boş vakit.'),
('B6416','كن في الدنيا كأنك غريب أو عابر سبيل','Dünyada bir garip, hatta bir yolcu gibi ol.'),
('B7376','لا يرحم الله من لا يرحم الناس','İnsanlara merhamet etmeyene Allah da merhamet etmez.'),
('B6029','إن من أخيركم أحسنكم خلقا','Ahlâkı en güzel olanınız, en hayırlılarınızdandır.'),
('B6094','إن الصدق يهدي إلى البر وإن البر يهدي إلى الجنة','Doğruluk iyiliğe götürür, iyilik de cennete götürür.'),
('B2442','ومن كان في حاجة أخيه كان الله في حاجته','Kim kardeşinin ihtiyacını giderirse Allah da onun ihtiyacını giderir.'),
('B6011','ترى المؤمنين في تراحمهم وتوادهم وتعاطفهم كمثل الجسد إذا اشتكى عضوا تداعى له سائر جسده بالسهر والحمى','Müminleri birbirlerine merhamet, sevgi ve şefkatte tek bir beden gibi görürsün. Bir organ rahatsızlanınca bütün beden uykusuzluk ve ateşle ona ortak olur.'),
('B481','إن المؤمن للمؤمن كالبنيان يشد بعضه بعضا','Mümin mümin için, parçaları birbirini sımsıkı tutan bir bina gibidir.'),
('B5986','من أحب أن يبسط له في رزقه وينسأ له في أثره فليصل رحمه','Rızkının genişletilmesini ve ömrünün uzatılmasını isteyen, akrabalık bağını gözetsin.'),
('B6406','كلمتان خفيفتان على اللسان ثقيلتان في الميزان حبيبتان إلى الرحمن سبحان الله العظيم سبحان الله وبحمده','Dile hafif, mizanda ağır, Rahmân’a sevimli iki söz vardır: Sübhânallâhi’l-azîm, sübhânallâhi ve bihamdihî.'),
('B1469','ومن يتصبر يصبره الله وما أعطي أحد عطاء خيرا وأوسع من الصبر','Kim sabretmeye çalışırsa Allah ona sabır verir. Hiç kimseye sabırdan daha hayırlı ve daha geniş bir nimet verilmemiştir.'),
('B6446','ليس الغنى عن كثرة العرض ولكن الغنى غنى النفس','Zenginlik mal çokluğu değildir; asıl zenginlik gönül zenginliğidir.'),
('B6116','لا تغضب','Kendisinden öğüt isteyen kişiye şöyle buyurdu: “Öfkelenme!”'),
('B2989','والكلمة الطيبة صدقة','Güzel söz sadakadır.'),
('B3461','بلغوا عني ولو آية','Benden bir ayet bile olsa (başkalarına) ulaştırın.'),
('B1417','اتقوا النار ولو بشق تمرة','Yarım hurma (sadaka vermek) ile de olsa ateşten korunun.'),
('M2699','ومن سلك طريقا يلتمس فيه علما سهل الله له به طريقا إلى الجنة','Kim ilim öğrenmek için bir yola girerse Allah ona cennete giden yolu kolaylaştırır.'),
('M2564','إن الله لا ينظر إلى صوركم وأموالكم ولكن ينظر إلى قلوبكم وأعمالكم','Allah sizin görünüşünüze ve mallarınıza bakmaz; kalplerinize ve amellerinize bakar.'),
('M2588','ما نقصت صدقة من مال وما زاد الله عبدا بعفو إلا عزا وما تواضع أحد لله إلا رفعه الله','Sadaka malı eksiltmez. Allah, affeden kulunun ancak şerefini artırır. Kim Allah için alçak gönüllü olursa Allah onu yükseltir.'),
('M2626','لا تحقرن من المعروف شيئا ولو أن تلقى أخاك بوجه طلق','Kardeşini güler yüzle karşılamak bile olsa hiçbir iyiliği küçümseme.'),
('M2553','البر حسن الخلق والإثم ما حاك في صدرك وكرهت أن يطلع عليه الناس','İyilik güzel ahlâktır. Günah ise içini rahatsız eden ve insanların bilmesini istemediğin şeydir.'),
('M2999','عجبا لأمر المؤمن إن أمره كله خير وليس ذاك لأحد إلا للمؤمن إن أصابته سراء شكر فكان خيرا له وإن أصابته ضراء صبر فكان خيرا له','Müminin hâli ne hoştur! Onun her işi hayırdır ve bu yalnız mümine özgüdür. Sevinince şükreder, bu onun için hayır olur; sıkıntıya düşünce sabreder, bu da onun için hayır olur.'),
('M223','الطهور شطر الإيمان','Temizlik imanın yarısıdır.'),
('M2664','احرص على ما ينفعك واستعن بالله ولا تعجز','Sana faydalı olana gayret et, Allah’tan yardım dile ve acizlik gösterme.'),
('M54','أولا أدلكم على شىء إذا فعلتموه تحاببتم أفشوا السلام بينكم','Yaptığınızda birbirinizi seveceğiniz bir şeyi size göstereyim mi? Aranızda selamı yayın.'),
('M1893','من دل على خير فله مثل أجر فاعله','Bir hayra yol gösterene, onu yapanın sevabı kadar sevap vardır.'),
('M2593','إن الله رفيق يحب الرفق','Allah refîktir (kullarına yumuşak davranır), yumuşak davranmayı sever.'),
('M55','الدين النصيحة','Din samimiyettir (nasihattir).'),
('T1924','الراحمون يرحمهم الرحمن ارحموا من في الأرض يرحمكم من في السماء','Merhamet edenlere Rahmân da merhamet eder. Yerdekilere merhamet edin ki göktekiler de size merhamet etsin.'),
('B1','إنما الأعمال بالنيات وإنما لكل امرئ ما نوى','Ameller niyetlere göredir. Herkes için ancak niyet ettiği vardır.'),
('B9','الحياء شعبة من الإيمان','Hayâ, imandan bir şubedir.'),
('B6117','الحياء لا يأتي إلا بخير','Hayâ ancak hayır getirir.'),
('T1954','من لا يشكر الناس لا يشكر الله','İnsanlara teşekkür etmeyen, Allah’a da şükretmez.'),
('B1427','اليد العليا خير من اليد السفلى','Veren el, alan elden üstündür.'),
('B6065','لا تباغضوا ولا تحاسدوا ولا تدابروا وكونوا عباد الله إخوانا','Birbirinize kin tutmayın, haset etmeyin, sırt çevirmeyin. Ey Allah’ın kulları, kardeş olun!'),
('B5143','إياكم والظن فإن الظن أكذب الحديث','Zandan sakının; çünkü zan, sözlerin en yalanıdır.'),
('B38','من صام رمضان إيمانا واحتسابا غفر له ما تقدم من ذنبه','Kim inanarak ve karşılığını Allah’tan bekleyerek Ramazan orucunu tutarsa geçmiş günahları bağışlanır.'),
('B1901','من قام ليلة القدر إيمانا واحتسابا غفر له ما تقدم من ذنبه','Kim inanarak ve karşılığını Allah’tan bekleyerek Kadir gecesini ibadetle geçirirse geçmiş günahları bağışlanır.'),
('B5641','ما يصيب المسلم من نصب ولا وصب ولا هم ولا حزن ولا أذى ولا غم حتى الشوكة يشاكها إلا كفر الله بها من خطاياه','Müslümanın başına gelen yorgunluk, hastalık, kaygı, üzüntü, eziyet ve keder, hatta kendisine batan bir diken sebebiyle Allah onun günahlarından bir kısmını örter.'),
('B5645','من يرد الله به خيرا يصب منه','Allah kimin için hayır dilerse onu sıkıntıyla sınar.'),
('B71','من يرد الله به خيرا يفقهه في الدين','Allah kimin için hayır dilerse onu dinde anlayış sahibi kılar.'),
('B2072','ما أكل أحد طعاما قط خيرا من أن يأكل من عمل يده','Hiç kimse, elinin emeğiyle kazandığından daha hayırlı bir yemek yememiştir.'),
('B2320','ما من مسلم يغرس غرسا أو يزرع زرعا فيأكل منه طير أو إنسان أو بهيمة إلا كان له به صدقة','Bir Müslüman ağaç diker ya da ekin eker de ondan bir kuş, insan veya hayvan yerse bu onun için sadaka olur.'),
('B2076','رحم الله رجلا سمحا إذا باع وإذا اشترى وإذا اقتضى','Satarken, alırken ve alacağını isterken kolaylık gösteren kimseye Allah rahmet etsin.'),
('B2443','انصر أخاك ظالما أو مظلوما','Kardeşine zalim de olsa mazlum da olsa yardım et. (Zalime yardım, onu zulümden alıkoymaktır.)'),
('B2447','الظلم ظلمات يوم القيامة','Zulüm, kıyamet gününde karanlıklardır.'),
('B2448','اتق دعوة المظلوم فإنها ليس بينها وبين الله حجاب','Mazlumun bedduasından sakın; çünkü onunla Allah arasında perde yoktur.'),
('B893','كلكم راع وكلكم مسئول عن رعيته','Hepiniz çobansınız ve hepiniz gözetiminizdekilerden sorumlusunuz.'),
('B6015','ما زال جبريل يوصيني بالجار حتى ظننت أنه سيورثه','Cebrâil bana komşu hakkında o kadar çok tavsiyede bulundu ki komşuyu komşuya mirasçı kılacak sandım.'),
('B5991','ليس الواصل بالمكافئ ولكن الواصل الذي إذا قطعت رحمه وصلها','Akrabalık bağını gözeten, iyiliğe karşılık veren değil, kendisiyle bağ kesildiğinde bile onu sürdürendir.'),
('B5984','لا يدخل الجنة قاطع','Akrabalık bağını koparan cennete giremez.'),
('B6056','لا يدخل الجنة قتات','Söz taşıyan cennete giremez.'),
('B5304','أنا وكافل اليتيم في الجنة هكذا','Ben ve yetimi gözeten kimse cennette şöyle (yan yana) olacağız.'),
('B5353','الساعي على الأرملة والمسكين كالمجاهد في سبيل الله','Dul kadınların ve yoksulların yardımına koşan, Allah yolunda cihat eden gibidir.'),
('B5997','من لا يرحم لا يرحم','Merhamet etmeyene merhamet edilmez.'),
('M2594','إن الرفق لا يكون في شىء إلا زانه ولا ينزع من شىء إلا شانه','Yumuşaklık, bulunduğu her şeyi güzelleştirir; çekilip alındığı her şeyi çirkinleştirir.'),
('B1426','خير الصدقة ما كان عن ظهر غنى','Sadakanın hayırlısı, ihtiyaç fazlasından verilendir.'),
('M482','أقرب ما يكون العبد من ربه وهو ساجد فأكثروا الدعاء','Kulun Rabbine en yakın olduğu an, secde hâlidir. Öyleyse (secdede) çok dua edin.'),
('M2963','انظروا إلى من أسفل منكم ولا تنظروا إلى من هو فوقكم','(Dünya nimetlerinde) sizden aşağıda olana bakın, üstünüzde olana bakmayın.'),
('M1054','قد أفلح من أسلم ورزق كفافا وقنعه الله بما آتاه','Müslüman olan, kendisine yetecek kadar rızık verilen ve Allah’ın verdiğine kanaat eden kimse kurtuluşa ermiştir.'),
('M1631','إذا مات الإنسان انقطع عنه عمله إلا من ثلاثة إلا من صدقة جارية أو علم ينتفع به أو ولد صالح يدعو له','İnsan ölünce ameli kesilir; şu üçü hariç: kalıcı sadaka, faydalanılan ilim ve kendisine dua eden hayırlı evlat.'),
('M101','من غشنا فليس منا','Bizi aldatan bizden değildir.'),
('M91','إن الله جميل يحب الجمال','Allah güzeldir, güzelliği sever.'),
('M91','لا يدخل الجنة من كان في قلبه مثقال ذرة من كبر','Kalbinde zerre kadar kibir bulunan cennete giremez.'),
('M38','قل آمنت بالله فاستقم','“Allah’a iman ettim” de, sonra dosdoğru ol.'),
('M671','أحب البلاد إلى الله مساجدها','Allah’a en sevimli yerler mescitlerdir.'),
('M408','من صلى على واحدة صلى الله عليه عشرا','Bana bir kez salavat getirene Allah on kez rahmet eder.'),
('B645','صلاة الجماعة تفضل صلاة الفذ بسبع وعشرين درجة','Cemaatle kılınan namaz, tek başına kılınan namazdan yirmi yedi derece üstündür.'),
('M725','ركعتا الفجر خير من الدنيا وما فيها','Sabah namazının iki rekât sünneti, dünyadan ve içindekilerden daha hayırlıdır.'),
('B574','من صلى البردين دخل الجنة','İki serin vaktin (sabah ve ikindi) namazını kılan cennete girer.'),
('B1773','العمرة إلى العمرة كفارة لما بينهما والحج المبرور ليس له جزاء إلا الجنة','Bir umre, diğer umreyle arasındaki günahlara kefarettir. Kabul edilmiş haccın karşılığı ise ancak cennettir.'),
('B1894','الصيام جنة','Oruç bir kalkandır.'),
('B1923','تسحروا فإن في السحور بركة','Sahur yapın; çünkü sahurda bereket vardır.'),
('B1957','لا يزال الناس بخير ما عجلوا الفطر','İnsanlar iftarda acele ettikleri sürece hayır üzere olurlar.'),
('B1904','للصائم فرحتان يفرحهما إذا أفطر فرح وإذا لقي ربه فرح بصومه','Oruçlunun iki sevinci vardır: İftar edince sevinir, Rabbine kavuşunca da orucuyla sevinir.'),
('B55','إذا أنفق الرجل على أهله يحتسبها فهو له صدقة','Kişi, sevabını Allah’tan umarak ailesine harcama yaparsa bu onun için sadakadır.'),
('B33','آية المنافق ثلاث إذا حدث كذب وإذا وعد أخلف وإذا اؤتمن خان','Münafığın belirtisi üçtür: Konuşunca yalan söyler, söz verince sözünden döner, kendisine güvenilince hainlik eder.'),
('B6168','المرء مع من أحب','Kişi sevdiğiyle beraberdir.'),
('B6133','لا يلدغ المؤمن من جحر واحد مرتين','Mümin, aynı delikten iki kez sokulmaz.'),
('B5534','مثل الجليس الصالح والسوء كحامل المسك ونافخ الكير','İyi arkadaşla kötü arkadaşın misali, misk taşıyanla körük üfleyen gibidir.'),
('B3336','الأرواح جنود مجندة فما تعارف منها ائتلف وما تناكر منها اختلف','Ruhlar bir araya gelmiş topluluklardır. Tanışanlar kaynaşır, tanışmayanlar ayrı düşer.'),
('B6340','يستجاب لأحدكم ما لم يعجل','Acele etmediği sürece her birinizin duası kabul edilir.'),
('B3194','إن رحمتي غلبت غضبي','Allah şöyle yazmıştır: “Rahmetim gazabıma üstün gelmiştir.”'),
('B7405','أنا عند ظن عبدي بي','Yüce Allah buyurur: “Ben, kulumun beni sandığı gibiyim.”'),
('B5999','لله أرحم بعباده من هذه بولدها','Allah kullarına, şu annenin çocuğuna olan merhametinden daha merhametlidir.'),
('B6487','حجبت النار بالشهوات وحجبت الجنة بالمكاره','Cehennem nefsin arzularıyla, cennet ise zorluklarla perdelenmiştir.'),
('B6488','الجنة أقرب إلى أحدكم من شراك نعله والنار مثل ذلك','Cennet her birinize ayakkabısının bağından daha yakındır; cehennem de öyledir.'),
('B6514','يتبع الميت ثلاثة فيرجع اثنان ويبقى معه واحد يتبعه أهله وماله وعمله فيرجع أهله وماله ويبقى عمله','Ölüyü üç şey takip eder; ikisi döner, biri kalır. Ailesi, malı ve ameli takip eder; ailesi ve malı döner, ameli kalır.'),
('T2380','ما ملأ آدمي وعاء شرا من بطن','İnsan, midesinden daha kötü bir kap doldurmamıştır.'),
('B5376','سم الله وكل بيمينك وكل مما يليك','Besmele çek, sağ elinle ye ve önünden ye.'),
('T1919','ليس منا من لم يرحم صغيرنا ويوقر كبيرنا','Küçüğümüze merhamet etmeyen, büyüğümüze saygı göstermeyen bizden değildir.'),
('B6231','يسلم الصغير على الكبير والمار على القاعد والقليل على الكثير','Küçük büyüğe, yürüyen oturana, az olan çok olana selam verir.'),
('B5373','أطعموا الجائع وعودوا المريض وفكوا العاني','Aç olanı doyurun, hastayı ziyaret edin, esiri kurtarın.'),
('B1240','حق المسلم على المسلم خمس رد السلام وعيادة المريض واتباع الجنائز وإجابة الدعوة وتشميت العاطس','Müslümanın Müslüman üzerindeki hakkı beştir: selamını almak, hastayken ziyaret etmek, cenazesine katılmak, davetine gitmek ve hapşırdığında ona dua etmek.'),
('B2442','ومن ستر مسلما ستره الله يوم القيامة','Kim bir Müslümanın ayıbını örterse Allah da kıyamet günü onun ayıbını örter.'),
('M2564','كل المسلم على المسلم حرام دمه وماله وعرضه','Her Müslümanın kanı, malı ve onuru diğer Müslümana dokunulmazdır.'),
('T1977','ليس المؤمن بالطعان ولا اللعان ولا الفاحش ولا البذيء','Mümin; insanları kötüleyen, lanet eden, çirkin işler yapan ve kaba konuşan biri değildir.'),
('T1987','اتق الله حيثما كنت وأتبع السيئة الحسنة تمحها وخالق الناس بخلق حسن','Nerede olursan ol Allah’tan sakın. Kötülüğün ardından onu silecek bir iyilik yap ve insanlara güzel ahlâkla davran.'),
('T2002','ما شىء أثقل في ميزان المؤمن يوم القيامة من خلق حسن','Kıyamet günü müminin terazisinde güzel ahlâktan daha ağır bir şey yoktur.'),
('T1162','أكمل المؤمنين إيمانا أحسنهم خلقا','Müminlerin iman bakımından en olgunu, ahlâkı en güzel olanıdır.'),
('T3895','خيركم خيركم لأهله وأنا خيركم لأهلي','Sizin en hayırlınız, ailesine karşı en hayırlı olandır. Ben de aileme karşı en hayırlı olanınızım.'),
('T2969','الدعاء هو العبادة','Dua, ibadetin ta kendisidir.'),
('T2518','دع ما يريبك إلى ما لا يريبك','Sana şüphe vereni bırak, şüphe vermeyene yönel.'),
('T2317','من حسن إسلام المرء تركه ما لا يعنيه','Kişinin kendisini ilgilendirmeyen şeyi bırakması, iyi bir Müslüman oluşundandır.'),
('T2516','احفظ الله يحفظك احفظ الله تجده تجاهك','Allah’ı gözet ki O da seni gözetsin. Allah’ı gözet ki O’nu yanında bulasın.'),
('T2499','كل ابن آدم خطاء وخير الخطائين التوابون','Her insan hata yapar. Hata yapanların en hayırlısı tövbe edenlerdir.'),
('I2340','لا ضرر ولا ضرار','Zarar vermek de zarara zararla karşılık vermek de yoktur.'),
('I2443','أعطوا الأجير أجره قبل أن يجف عرقه','İşçiye ücretini teri kurumadan verin.'),
('T2369','المستشار مؤتمن','Kendisine danışılan kişi, güvenilen kişidir.'),
('T2910','من قرأ حرفا من كتاب الله فله به حسنة والحسنة بعشر أمثالها','Kim Allah’ın kitabından bir harf okursa ona bir sevap vardır; her sevap da on katıyla karşılık görür.'),
('M798','الماهر بالقرآن مع السفرة الكرام البررة','Kur’an’ı güzelce okuyan, değerli ve itaatkâr elçi meleklerle beraberdir.'),
('M804','اقرءوا القرآن فإنه يأتي يوم القيامة شفيعا لأصحابه','Kur’an okuyun; çünkü o, kıyamet günü kendisini okuyanlara şefaatçi olarak gelir.'),
('M2137','أحب الكلام إلى الله أربع سبحان الله والحمد لله ولا إله إلا الله والله أكبر','Allah’a en sevimli sözler dörttür: sübhânallah, elhamdülillah, lâ ilâhe illallah ve Allahu ekber.'),
('M2734','إن الله ليرضى عن العبد أن يأكل الأكلة فيحمده عليها أو يشرب الشربة فيحمده عليها','Allah, bir şey yiyince veya içince bundan dolayı kendisine hamdeden kuldan razı olur.'),
('M2699','من نفس عن مؤمن كربة من كرب الدنيا نفس الله عنه كربة من كرب يوم القيامة','Kim bir müminin dünya sıkıntılarından birini giderirse Allah da onun kıyamet günü sıkıntılarından birini giderir.'),
('M2699','والله في عون العبد ما كان العبد في عون أخيه','Kul, kardeşinin yardımında olduğu sürece Allah da kulun yardımındadır.'),
('M2699','ومن يسر على معسر يسر الله عليه في الدنيا والآخرة','Kim darda kalana kolaylık gösterirse Allah da ona dünyada ve ahirette kolaylık gösterir.'),
('B39','إن الدين يسر','Bu din kolaylıktır.'),
('M91','الكبر بطر الحق وغمط الناس','Kibir, gerçeği kabul etmemek ve insanları küçümsemektir.'),
('B2363','في كل كبد رطبة أجر','Her canlıya yapılan iyilikte sevap vardır.'),
('B1283','إنما الصبر عند الصدمة الأولى','Asıl sabır, musibetle ilk karşılaşıldığı anda gösterilendir.'),
('D4344','أفضل الجهاد كلمة عدل عند سلطان جائر','Cihadın en faziletlisi, zalim yöneticinin karşısında söylenen doğru sözdür.'),
('M245','من توضأ فأحسن الوضوء خرجت خطاياه من جسده حتى تخرج من تحت أظفاره','Kim güzelce abdest alırsa günahları, tırnaklarının altına varıncaya kadar bedeninden çıkar.'),
]
hadisler = []
for kod, p, t in HADIS:
    a, k = kaynaktan(kod, p); hadisler.append(dict(arapca=a, turkce=t, kaynak=k))

# Kur'an dualari: (ayet, duanin basladigi kelime, bittigi kelime(haric), Turkce)
KDUA = [
('2:201',3,None,'Rabbimiz! Bize dünyada da iyilik ver, ahirette de iyilik ver ve bizi ateş azabından koru.'),
('2:286',14,48,'Rabbimiz! Unutur ya da yanılırsak bizi sorumlu tutma. Rabbimiz! Bizden öncekilere yüklediğin gibi bize ağır yük yükleme. Rabbimiz! Gücümüzün yetmediğini bize taşıtma. Bizi affet, bizi bağışla, bize merhamet et.'),
('3:8',0,None,'Rabbimiz! Bizi doğru yola ilettikten sonra kalplerimizi eğriltme. Bize katından rahmet bağışla. Şüphesiz sen çok bağışta bulunansın.'),
('3:16',2,None,'Rabbimiz! Biz iman ettik; günahlarımızı bağışla ve bizi ateş azabından koru.'),
('3:147',6,None,'Rabbimiz! Günahlarımızı ve işimizdeki taşkınlıklarımızı bağışla, ayaklarımızı sağlam bastır ve inkâr eden topluluğa karşı bize yardım et.'),
('3:193',11,None,'Rabbimiz! Günahlarımızı bağışla, kötülüklerimizi ört ve canımızı iyilerle beraber al.'),
('7:23',1,None,'Rabbimiz! Biz kendimize zulmettik. Bizi bağışlamaz ve bize merhamet etmezsen elbette kaybedenlerden oluruz.'),
('7:126',11,None,'Rabbimiz! Üzerimize sabır yağdır ve canımızı Müslüman olarak al.'),
('14:40',0,None,'Rabbim! Beni ve soyumdan gelecekleri namazı dosdoğru kılanlardan eyle. Rabbimiz! Duamı kabul et.'),
('14:41',0,None,'Rabbimiz! Hesabın görüleceği gün beni, anne babamı ve müminleri bağışla.'),
('17:24',7,None,'Rabbim! Onlar beni küçükken nasıl yetiştirdilerse sen de onlara öyle merhamet et.'),
('17:80',1,None,'Rabbim! Gireceğim yere doğrulukla girmemi, çıkacağım yerden doğrulukla çıkmamı sağla. Bana katından yardım edici bir güç ver.'),
('18:10',6,None,'Rabbimiz! Bize katından bir rahmet ver ve şu işimizde bize doğruyu ve kurtuluşu hazırla.'),
('20:25-26',1,None,'Rabbim! Göğsümü genişlet ve işimi kolaylaştır.'),
('20:114',16,None,'Rabbim! İlmimi artır.'),
('21:83',5,None,'Başıma bir dert geldi; sen merhametlilerin en merhametlisisin.'),
('21:87',14,None,'Senden başka ilâh yoktur. Seni tenzih ederim. Gerçekten ben zalimlerden oldum.'),
('21:89',4,None,'Rabbim! Beni tek başıma bırakma. Sen vârislerin en hayırlısısın.'),
('23:97-98',1,None,'Rabbim! Şeytanların kışkırtmalarından sana sığınırım. Yanımda bulunmalarından da sana sığınırım Rabbim.'),
('23:109',6,None,'Rabbimiz! İman ettik; bizi bağışla, bize merhamet et. Sen merhamet edenlerin en hayırlısısın.'),
('23:118',1,None,'Rabbim! Bağışla ve merhamet et. Sen merhamet edenlerin en hayırlısısın.'),
('25:74',2,None,'Rabbimiz! Bize gözümüzün aydınlığı olacak eşler ve çocuklar bağışla ve bizi takvâ sahiplerine önder eyle.'),
('27:19',5,None,'Rabbim! Bana ve anne babama verdiğin nimete şükretmemi ve razı olacağın iyi işler yapmamı nasip et. Rahmetinle beni salih kullarının arasına kat.'),
('28:24',7,None,'Rabbim! Bana indireceğin her hayra muhtacım.'),
('59:10',5,None,'Rabbimiz! Bizi ve bizden önce iman etmiş kardeşlerimizi bağışla. Kalplerimizde iman edenlere karşı kin bırakma. Rabbimiz! Sen çok şefkatli, çok merhametlisin.'),
('60:4',46,None,'Rabbimiz! Yalnız sana dayandık, yalnız sana yöneldik. Dönüş de ancak sanadır.'),
('66:8',36,None,'Rabbimiz! Nurumuzu tamamla ve bizi bağışla. Şüphesiz senin her şeye gücün yeter.'),
]
dualar = []
for r, i, j, t in KDUA:
    s, a, b = aralik(r)
    kel = ' '.join(AR[s, n].strip() for n in range(a, b+1)).split()[i:j]
    dualar.append(dict(arapca=' '.join(kel), turkce=t, kaynak=ref(s, a, b)))
# Ayetin icinden parca ile secilen dualar: parca ayette birebir aranir.
KPARCA = [
('1:6-7','اهدنا الصراط المستقيم صراط الذين أنعمت عليهم غير المغضوب عليهم ولا الضالين','Bizi doğru yola ilet; nimet verdiklerinin yoluna, gazaba uğrayanların ve sapanların yoluna değil.'),
('2:127','ربنا تقبل منا إنك أنت السميع العليم','Rabbimiz! Bizden kabul buyur. Şüphesiz sen her şeyi işiten ve bilensin.'),
('2:250','ربنا أفرغ علينا صبرا وثبت أقدامنا وانصرنا على القوم الكافرين','Rabbimiz! Üzerimize sabır yağdır, ayaklarımızı sağlam bastır ve inkâr eden topluluğa karşı bize yardım et.'),
('3:38','رب هب لي من لدنك ذرية طيبة إنك سميع الدعاء','Rabbim! Bana katından temiz bir nesil bağışla. Şüphesiz sen duayı işitensin.'),
('3:53','ربنا آمنا بما أنزلت واتبعنا الرسول فاكتبنا مع الشاهدين','Rabbimiz! İndirdiğine iman ettik ve peygambere uyduk. Bizi şahitlik edenlerle beraber yaz.'),
('3:173','حسبنا الله ونعم الوكيل','Allah bize yeter. O ne güzel vekildir.'),
('3:191','ربنا ما خلقت هذا باطلا سبحانك فقنا عذاب النار','Rabbimiz! Sen bunu boşuna yaratmadın. Seni tenzih ederiz; bizi ateş azabından koru.'),
('3:194','ربنا وآتنا ما وعدتنا على رسلك ولا تخزنا يوم القيامة إنك لا تخلف الميعاد','Rabbimiz! Peygamberlerin aracılığıyla bize vaat ettiklerini ver ve kıyamet günü bizi rezil etme. Şüphesiz sen sözünden dönmezsin.'),
('7:89','ربنا افتح بيننا وبين قومنا بالحق وأنت خير الفاتحين','Rabbimiz! Bizimle kavmimiz arasında hak ile hükmet. Sen hükmedenlerin en hayırlısısın.'),
('9:129','حسبي الله لا إله إلا هو عليه توكلت وهو رب العرش العظيم','Allah bana yeter. O’ndan başka ilâh yoktur. Yalnız O’na tevekkül ettim. O, büyük arşın Rabbidir.'),
('10:85-86','ربنا لا تجعلنا فتنة للقوم الظالمين ونجنا برحمتك من القوم الكافرين','Rabbimiz! Bizi zalimler topluluğu için bir imtihan konusu yapma ve rahmetinle bizi inkâr eden topluluktan kurtar.'),
('11:47','رب إني أعوذ بك أن أسألك ما ليس لي به علم وإلا تغفر لي وترحمني أكن من الخاسرين','Rabbim! Hakkında bilgim olmayan şeyi istemekten sana sığınırım. Beni bağışlamaz ve bana merhamet etmezsen kaybedenlerden olurum.'),
('12:101','أنت وليي في الدنيا والآخرة توفني مسلما وألحقني بالصالحين','Dünyada da ahirette de velim sensin. Canımı Müslüman olarak al ve beni salihlerin arasına kat.'),
('23:29','رب أنزلني منزلا مباركا وأنت خير المنزلين','Rabbim! Beni bereketli bir yere indir. Sen konuk edenlerin en hayırlısısın.'),
('25:65','ربنا اصرف عنا عذاب جهنم','Rabbimiz! Cehennem azabını bizden uzaklaştır.'),
('26:83','رب هب لي حكما وألحقني بالصالحين','Rabbim! Bana hikmet bağışla ve beni salihlerin arasına kat.'),
('26:87','ولا تخزني يوم يبعثون','(Rabbim!) İnsanların diriltileceği gün beni utandırma.'),
('28:16','رب إني ظلمت نفسي فاغفر لي','Rabbim! Ben kendime zulmettim, beni bağışla.'),
('28:21','رب نجني من القوم الظالمين','Rabbim! Beni zalimler topluluğundan kurtar.'),
('29:30','رب انصرني على القوم المفسدين','Rabbim! Bozguncular topluluğuna karşı bana yardım et.'),
('37:100','رب هب لي من الصالحين','Rabbim! Bana salihlerden olacak bir evlat bağışla.'),
('46:15','وأصلح لي في ذريتي إني تبت إليك وإني من المسلمين','(Rabbim!) Soyumdan gelenleri de benim için salih kıl. Ben sana tövbe ettim ve ben Müslümanlardanım.'),
('60:5','ربنا لا تجعلنا فتنة للذين كفروا واغفر لنا ربنا إنك أنت العزيز الحكيم','Rabbimiz! Bizi inkâr edenler için bir imtihan konusu yapma, bizi bağışla. Rabbimiz! Şüphesiz sen güçlüsün, hikmet sahibisin.'),
('66:11','رب ابن لي عندك بيتا في الجنة','Rabbim! Bana katında, cennette bir ev yap.'),
('71:28','رب اغفر لي ولوالدي ولمن دخل بيتي مؤمنا وللمؤمنين والمؤمنات','Rabbim! Beni, anne babamı, evime mümin olarak gireni, bütün mümin erkekleri ve kadınları bağışla.'),
]
for r, p, t in KPARCA:
    s, a, b = aralik(r); tam = ' '.join(AR[s, n].strip() for n in range(a, b+1))
    harf, yer = sade(tam); i = harf.find(sade(p)[0])
    if i < 0: sys.exit(f'AYETTE YOK: {r} {p}')
    son = yer[i+len(sade(p)[0])-1] + 1
    while son < len(tam) and '\u064b' <= tam[son] <= '\u0670' and not HARF.match(tam[son]): son += 1
    dualar.append(dict(arapca=tam[yer[i]:son], turkce=t, kaynak=ref(s, a, b)))
HDUA = [
('M2721','اللهم إني أسألك الهدى والتقى والعفاف والغنى','Allah’ım! Senden hidayet, takvâ, iffet ve gönül zenginliği isterim.'),
('M2720','اللهم أصلح لي ديني الذي هو عصمة أمري وأصلح لي دنياى التي فيها معاشي وأصلح لي آخرتي التي فيها معادي','Allah’ım! İşimin koruyucusu olan dinimi, geçimimin bulunduğu dünyamı ve dönüp varacağım ahiretimi düzelt.'),
('M2722','اللهم إني أعوذ بك من علم لا ينفع ومن قلب لا يخشع ومن نفس لا تشبع ومن دعوة لا يستجاب لها','Allah’ım! Fayda vermeyen ilimden, ürpermeyen kalpten, doymayan nefisten ve kabul olunmayan duadan sana sığınırım.'),
('M2725','اللهم اهدني وسددني','Allah’ım! Beni doğru yola ilet ve o yolda dosdoğru kıl.'),
('M2739','اللهم إني أعوذ بك من زوال نعمتك وتحول عافيتك وفجاءة نقمتك وجميع سخطك','Allah’ım! Nimetinin yok olmasından, verdiğin afiyetin bozulmasından, ansızın gelecek cezandan ve her türlü gazabından sana sığınırım.'),
('B6369','اللهم إني أعوذ بك من الهم والحزن والعجز والكسل والجبن والبخل وضلع الدين وغلبة الرجال','Allah’ım! Kaygıdan ve üzüntüden, acizlikten ve tembellikten, korkaklıktan ve cimrilikten, borç yükünden ve insanların baskısından sana sığınırım.'),
('B6326','اللهم إني ظلمت نفسي ظلما كثيرا ولا يغفر الذنوب إلا أنت فاغفر لي مغفرة من عندك وارحمني إنك أنت الغفور الرحيم','Allah’ım! Ben kendime çok zulmettim. Günahları ancak sen bağışlarsın. Katından bir mağfiretle beni bağışla ve bana merhamet et. Şüphesiz sen çok bağışlayan, çok merhamet edensin.'),
('D1522','اللهم أعني على ذكرك وشكرك وحسن عبادتك','Allah’ım! Seni anmak, sana şükretmek ve sana güzelce kulluk etmek için bana yardım et.'),
('T3522','ثبت قلبي على دينك','(Ey kalpleri hâlden hâle çeviren!) Kalbimi dinin üzere sabit kıl.'),
('T3513','اللهم إنك عفو كريم تحب العفو فاعف عني','Allah’ım! Sen çok affedicisin, cömertsin, affetmeyi seversin; beni affet.'),
('I925','اللهم إني أسألك علما نافعا ورزقا طيبا وعملا متقبلا','Allah’ım! Senden faydalı ilim, temiz rızık ve kabul edilmiş amel isterim.'),
('D5074','اللهم إني أسألك العافية في الدنيا والآخرة','Allah’ım! Senden dünyada ve ahirette afiyet isterim.'),
('D5090','اللهم عافني في بدني اللهم عافني في سمعي اللهم عافني في بصري','Allah’ım! Bedenime afiyet ver. Allah’ım! Kulağıma afiyet ver. Allah’ım! Gözüme afiyet ver.'),
('M483','اللهم اغفر لي ذنبي كله دقه وجله وأوله وآخره وعلانيته وسره','Allah’ım! Günahlarımın hepsini; küçüğünü büyüğünü, ilkini sonunu, açığını gizlisini bağışla.'),
('M2696','اللهم اغفر لي وارحمني واهدني وارزقني','Allah’ım! Beni bağışla, bana merhamet et, beni doğru yola ilet ve bana rızık ver.'),
('M2655','اللهم مصرف القلوب صرف قلوبنا على طاعتك','Ey kalpleri yönlendiren Allah’ım! Kalplerimizi sana itaate yönelt.'),
('T3388','بسم الله الذي لا يضر مع اسمه شىء في الأرض ولا في السماء وهو السميع العليم','Adı anıldığında yerde ve gökte hiçbir şeyin zarar veremeyeceği Allah’ın adıyla. O, her şeyi işiten ve bilendir.'),
('M2708','أعوذ بكلمات الله التامات من شر ما خلق','Yarattıklarının şerrinden Allah’ın eksiksiz kelimelerine sığınırım.'),
('B6346','لا إله إلا الله العظيم الحليم لا إله إلا الله رب العرش العظيم','Azîm ve Halîm olan Allah’tan başka ilâh yoktur. Büyük arşın Rabbi Allah’tan başka ilâh yoktur.'),
('T3563','اللهم اكفني بحلالك عن حرامك وأغنني بفضلك عمن سواك','Allah’ım! Helâlinle yetindirip beni haramından koru; lütfunla beni senden başkasına muhtaç etme.'),
('D5090','اللهم رحمتك أرجو فلا تكلني إلى نفسي طرفة عين وأصلح لي شأني كله','Allah’ım! Rahmetini umuyorum. Beni göz açıp kapayıncaya kadar bile nefsime bırakma ve her işimi düzelt.'),
('T3524','يا حي يا قيوم برحمتك أستغيث','Ey Hayy ve Kayyûm olan! Rahmetinle yardım dilerim.'),
('T3391','اللهم بك أصبحنا وبك أمسينا وبك نحيا وبك نموت وإليك','Allah’ım! Seninle sabaha erdik, seninle akşama erdik. Seninle yaşar, seninle ölürüz.'),
('B6312','الحمد لله الذي أحيانا بعد ما أماتنا وإليه النشور','Bizi öldürdükten (uyuttuktan) sonra dirilten Allah’a hamdolsun. Dönüş O’nadır.'),
('M486','اللهم أعوذ برضاك من سخطك وبمعافاتك من عقوبتك','Allah’ım! Gazabından rızana, cezandan affına sığınırım.'),
('B832','اللهم إني أعوذ بك من عذاب القبر وأعوذ بك من فتنة المسيح الدجال وأعوذ بك من فتنة المحيا وفتنة الممات','Allah’ım! Kabir azabından, Mesîh Deccâl’in fitnesinden, hayatın ve ölümün fitnesinden sana sığınırım.'),
('B6316','اللهم اجعل في قلبي نورا وفي بصري نورا وفي سمعي نورا','Allah’ım! Kalbimde bir nur, gözümde bir nur, kulağımda bir nur yarat.'),
('T3599','اللهم انفعني بما علمتني وعلمني ما ينفعني وزدني علما','Allah’ım! Bana öğrettiklerinle beni faydalandır, bana fayda verecek olanı öğret ve ilmimi artır.'),
('B6306','اللهم أنت ربي لا إله إلا أنت خلقتني وأنا عبدك وأنا على عهدك ووعدك ما استطعت','Allah’ım! Sen Rabbimsin, senden başka ilâh yoktur. Beni sen yarattın, ben senin kulunum. Gücüm yettiğince sana verdiğim söze bağlıyım.'),
('D1529','رضيت بالله ربا وبالإسلام دينا وبمحمد رسولا','Rab olarak Allah’tan, din olarak İslâm’dan, resul olarak Muhammed’den razı oldum.'),
('T3426','بسم الله توكلت على الله لا حول ولا قوة إلا بالله','Allah’ın adıyla. Allah’a tevekkül ettim. Güç ve kuvvet ancak Allah’ındır.'),
('M713','اللهم افتح لي أبواب رحمتك','Allah’ım! Bana rahmet kapılarını aç.'),
('M713','اللهم إني أسألك من فضلك','Allah’ım! Senden lütfunu isterim.'),
('M591','اللهم أنت السلام ومنك السلام تباركت ذا الجلال والإكرام','Allah’ım! Sen Selâm’sın, esenlik sendendir. Ey celâl ve ikram sahibi, sen yücesin.'),
('D792','اللهم إني أسألك الجنة وأعوذ بك من النار','Allah’ım! Senden cenneti isterim, ateşten sana sığınırım.'),
('B5743','اللهم رب الناس أذهب الباس اشفه وأنت الشافي لا شفاء إلا شفاؤك','İnsanların Rabbi Allah’ım! Sıkıntıyı gider, ona şifa ver. Şifa veren sensin, senin şifandan başka şifa yoktur.'),
('M2726','سبحان الله وبحمده عدد خلقه ورضا نفسه وزنة عرشه ومداد كلماته','Yarattıkları sayısınca, razı olacağı kadar, arşının ağırlığınca ve kelimelerinin mürekkebi kadar Allah’ı hamd ile tesbih ederim.'),
]
for kod, p, t in HDUA:
    a, k = kaynaktan(kod, p if kod != 'T3522' else 'يا مقلب القلوب ' + p); dualar.append(dict(arapca=a, turkce=t.replace('(Ey kalpleri hâlden hâle çeviren!)', 'Ey kalpleri hâlden hâle çeviren!'), kaynak=k))

for d in ayetler + hadisler + dualar:
    assert '\ufffd' not in d['arapca'] and d['arapca'] and d['turkce'].count('"') % 2 == 0, d
for l in (ayetler, hadisler, dualar):
    g = [d['arapca'] for d in l]; assert len(set(g)) == len(g), [x for x in g if g.count(x) > 1]
json.dump(dict(ayetler=ayetler, hadisler=hadisler, dualar=dualar), open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(ayetler), len(hadisler), len(dualar))
