import re
import emoji
from hazm import Normalizer
from nltk.corpus import stopwords


normalizer = Normalizer()

try:
    from hazm import stopwords_list
    stopwords_fa = set(stopwords_list())
except Exception:
    # fallback اگر hazm stopwords_list در دسترس نبود
    stopwords_fa = {
        'و', 'در', 'به', 'از', 'که', 'این', 'را', 'با', 'است', 'برای',
        'آن', 'یک', 'خود', 'تا', 'کرد', 'بر', 'هم', 'نیز', 'گفت', 'شد',
        'می', 'وی', 'اما', 'همه', 'دارد', 'بود', 'ها', 'من', 'تو', 'او',
        'ما', 'شما', 'ایشان', 'آنها', 'آنان', 'چون', 'اگر', 'ولی', 'پس',
        'یا', 'نه', 'بله', 'آری', 'هر', 'چه', 'کی', 'چند', 'چگونه', 'کجا',
        'چرا', 'زیرا', 'چو', 'گر', 'ور', 'اندر', 'بدان', 'بدین',
    }

stopwords_en = set(stopwords.words('english'))

punct_pattern = re.compile(r'[^\w\s]')
persian_pattern = re.compile(r'[\u0600-\u06FF]')
english_pattern = re.compile(r'[a-zA-Z]')

# --- کلمات مبهم (هم فینگلیش هم انگلیسی) ---
ambiguous_words = {'to', 'in', 'man', 'bad', 'kam', 'dar', 'bar', 'do', 'be', 'ke', 'na'}

# --- دیکشنری فینگلیش به فارسی (کامل از کد تو) ---
finglish_to_farsi = {
    'va': 'و', 'o': 'و', 'az': 'از', 'be': 'به', 'ba': 'با',
    'dar': 'در', 'too': 'تو', 'baraye': 'برای', 'bara': 'برا',
    'ke': 'که', 'inke': 'اینکه', 'vali': 'ولی', 'ama': 'اما',
    'ya': 'یا', 'ta': 'تا', 'chon': 'چون', 'agar': 'اگر',
    'age': 'اگه', 'pas': 'پس', 'ham': 'هم', 'hamishe': 'همیشه',
    'mesle': 'مثل', 'nesbat': 'نسبت', 'bejaye': 'بجای',
    'bedoone': 'بدون', 'bedune': 'بدون', 'bade': 'بعد', 'ghablan': 'قبلاً',
    'man': 'من', 'to': 'تو', 'ma': 'ما', 'shoma': 'شما',
    'in': 'این', 'oon': 'اون', 'on': 'اون', 'un': 'اون',
    'hame': 'همه', 'hamechi': 'همه‌چی', 'hamechiz': 'همه‌چیز',
    'khodam': 'خودم', 'khodet': 'خودت', 'khodesh': 'خودش',
    'bod': 'بود', 'bood': 'بود', 'bud': 'بود', 'bude': 'بوده',
    'budam': 'بودم', 'bodi': 'بودی', 'bodan': 'بودن', 'bodand': 'بودن',
    'shod': 'شد', 'shode': 'شده', 'shodeh': 'شده', 'mishod': 'می‌شد',
    'mishe': 'میشه', 'nemishe': 'نمیشه', 'beshe': 'بشه', 'bashe': 'باشه',
    'resid': 'رسید', 'reside': 'رسیده', 'mirese': 'می‌رسه', 'berese': 'برسه',
    'omad': 'اومد', 'oomad': 'اومد', 'ovord': 'آورد', 'ovordan': 'آوردن',
    'ferestad': 'فرستاد', 'ferestadan': 'فرستادن', 'ferestade': 'فرستاده',
    'dadam': 'دادم', 'dadan': 'دادن', 'dad': 'داد', 'midad': 'می‌داد',
    'gereftam': 'گرفتم', 'gerefte': 'گرفته', 'gereft': 'گرفت',
    'khordam': 'خوردم', 'khord': 'خورد', 'bokhoram': 'بخورم',
    'didam': 'دیدم', 'did': 'دید', 'goft': 'گفت', 'goftan': 'گفتن',
    'kardam': 'کردم', 'kard': 'کرد', 'kardan': 'کردن', 'konid': 'کنید',
    'konan': 'کنن', 'konin': 'کنین', 'mikonam': 'می‌کنم', 'mikonan': 'می‌کنن',
    'mikonm': 'می‌کنم', 'kardand': 'کردن', 'kardim': 'کردیم',
    'dasht': 'داشت', 'dashtam': 'داشتم', 'dashtan': 'داشتن',
    'nadasht': 'نداشت', 'nadashtam': 'نداشتم', 'nadashtan': 'نداشتن',
    'nist': 'نیست', 'nistam': 'نیستم', 'nistand': 'نیستن',
    'nabod': 'نبود', 'nabood': 'نبود', 'nashod': 'نشد',
    'nazashte': 'نذاشته', 'nazashtan': 'نذاشتن', 'nazasht': 'نذاشت',
    'gozashte': 'گذاشته', 'gozashtan': 'گذاشتن', 'gozasht': 'گذاشت',
    'dare': 'داره', 'daran': 'دارن', 'nadare': 'نداره',
    'khub': 'خوب', 'khoob': 'خوب', 'khob': 'خوب', 'kheili': 'خیلی',
    'kheyli': 'خیلی', 'khili': 'خیلی', 'kheilii': 'خیلی', 'khyli': 'خیلی',
    'kholi': 'خیلی', 'besiar': 'بسیار', 'besyar': 'بسیار',
    'bad': 'بد', 'badtar': 'بدتر', 'badish': 'بدیش',
    'ali': 'عالی', 'awli': 'عالی', 'aali': 'عالی', 'alii': 'عالی',
    'alieee': 'عالی', 'aliii': 'عالی',
    'fogholade': 'فوق‌العاده',
    'eftezah': 'افتضاح', 'eftzah': 'افتضاح',
    'khoshmaze': 'خوشمزه', 'khoshmazeh': 'خوشمزه', 'khoshmazze': 'خوشمزه',
    'khosh': 'خوش', 'maze': 'مزه', 'tame': 'طعم', 'tamesh': 'طعمش',
    'tam': 'طعم', 'mazze': 'مزه', 'mazash': 'مزش',
    'sard': 'سرد', 'garm': 'گرم', 'daghe': 'داغ', 'dagh': 'داغ',
    'taze': 'تازه', 'munde': 'مانده', 'bayat': 'بیات', 'sokhte': 'سوخته',
    'kham': 'خام', 'pokhte': 'پخته', 'napokhte': 'ناپخته',
    'charb': 'چرب', 'roghan': 'روغن', 'shur': 'شور', 'shirin': 'شیرین',
    'torsh': 'ترش', 'tond': 'تند', 'kamtar': 'کمتر', 'bishtar': 'بیشتر',
    'kamelan': 'کاملاً', 'aslan': 'اصلاً', 'vaghean': 'واقعاً',
    'vaghan': 'واقعاً', 'vaqean': 'واقعاً', 'hich': 'هیچ',
    'ghaza': 'غذا', 'ghazaa': 'غذا', 'ghazam': 'غذام', 'ghazash': 'غذاش',
    'ghazahash': 'غذاهاش', 'ghazaye': 'غذای', 'ghazaha': 'غذاها',
    'pizza': 'پیتزا', 'pitza': 'پیتزا', 'pitzash': 'پیتزاش',
    'pitzaa': 'پیتزا', 'pitzaro': 'پیتزا رو',
    'berger': 'برگر', 'bergerator': 'برگراتور', 'bergerha': 'برگرها',
    'sandwich': 'ساندویچ', 'sandevic': 'ساندویچ', 'sandevicjetoon': 'ساندویچتون',
    'sandeviche': 'ساندویچ', 'sandevich': 'ساندویچ',
    'morgh': 'مرغ', 'morgha': 'مرغا', 'morghe': 'مرغ', 'morghesh': 'مرغش',
    'gusht': 'گوشت', 'goosht': 'گوشت', 'gushtesho': 'گوشتشو',
    'sibzamini': 'سیب‌زمینی', 'sib': 'سیب', 'zamini': 'زمینی',
    'sibzaminiha': 'سیب‌زمینی‌ها',
    'salad': 'سالاد', 'sos': 'سس', 'sosesh': 'سسش', 'sose': 'سس',
    'noon': 'نون', 'nun': 'نون', 'nune': 'نون', 'nonesh': 'نونش',
    'nooshabe': 'نوشابه', 'noshabe': 'نوشابه', 'noshabeye': 'نوشابه',
    'cake': 'کیک', 'keyk': 'کیک', 'shirini': 'شیرینی',
    'bastani': 'بستنی', 'chips': 'چیپس', 'kabab': 'کباب', 'kebab': 'کباب',
    'jooje': 'جوجه', 'juje': 'جوجه', 'jojash': 'جوجه‌ش',
    'gharch': 'قارچ', 'gharche': 'قارچ', 'piaz': 'پیاز',
    'goje': 'گوجه', 'kaho': 'کاهو', 'khiar': 'خیار',
    'non': 'نون', 'nan': 'نون', 'berenj': 'برنج', 'khoresht': 'خورشت',
    'mive': 'میوه', 'miveha': 'میوه‌ها', 'sabzi': 'سبزی', 'sabzijat': 'سبزیجات',
    'peyk': 'پیک', 'peyke': 'پیک', 'peykam': 'پیکم', 'peykash': 'پیکش',
    'peykton': 'پیکتون', 'peykaton': 'پیکتون', 'peyktonam': 'پیکتونم',
    'ersal': 'ارسال', 'ersale': 'ارسال', 'bastebandi': 'بسته‌بندی',
    'baste': 'بسته', 'basteh': 'بسته',
    'mersi': 'مرسی', 'merci': 'مرسی', 'merc': 'مرسی', 'merciiu': 'مرسی',
    'mamnoon': 'ممنون', 'mamnun': 'ممنون', 'mamnon': 'ممنون',
    'mamnoonam': 'ممنونم', 'mamnonam': 'ممنونم',
    'dametoon': 'دمتون', 'dametun': 'دمتون', 'damet': 'دمت',
    'dasteton': 'دستتون', 'dard': 'درد',
    'nakone': 'نکنه', 'tashakor': 'تشکر', 'tashakoor': 'تشکر',
    'lotf': 'لطف', 'lotfan': 'لطفاً',
    'sefaresh': 'سفارش', 'sefaresham': 'سفارشم', 'sefaresho': 'سفارشو',
    'sefareshat': 'سفارشات', 'sefareshi': 'سفارشی',
    'dir': 'دیر', 'zud': 'زود', 'sari': 'سریع', 'soraat': 'سرعت',
    'tul': 'طول', 'tool': 'طول', 'keshid': 'کشید', 'keshide': 'کشیده',
    'saat': 'ساعت', 'dagheghe': 'دقیقه', 'deyghe': 'دقیقه',
    'rooz': 'روز', 'haft': 'هفت', 'mah': 'ماه', 'sal': 'سال',
    'dafe': 'دفعه', 'dafeye': 'دفعه', 'bar': 'بار', 'bare': 'باره',
    'emrooz': 'امروز', 'farda': 'فردا', 'diruz': 'دیروز', 'alan': 'الان',
    'avalin': 'اولین', 'avval': 'اول', 'dovom': 'دوم', 'dovomin': 'دومین',
    'hajm': 'حجم', 'hajmesh': 'حجمش', 'hajme': 'حجم',
    'kochik': 'کوچیک', 'bozorg': 'بزرگ',
    'kam': 'کم', 'ziad': 'زیاد', 'zyadi': 'زیادی',
    'yekam': 'یکم', 'ye': 'یه', 'yek': 'یک', 'do': 'دو', 'se': 'سه',
    'chahar': 'چهار', 'panj': 'پنج',
    'gerun': 'گرون', 'geroon': 'گرون', 'gerone': 'گرونه',
    'gheymat': 'قیمت', 'gheimat': 'قیمت', 'gheymatesh': 'قیمتش',
    'gheimatesh': 'قیمتش', 'gheymateshun': 'قیمتشون',
    'arzesh': 'ارزش', 'arzun': 'ارزون', 'takhfif': 'تخفیف',
    'toman': 'تومن', 'tuman': 'تومن',
    'reza': 'رضا', 'razi': 'راضی', 'rezayat': 'رضایت',
    'pishnahad': 'پیشنهاد',
    'moshkel': 'مشکل', 'moshkeli': 'مشکلی', 'eshkal': 'اشکال',
    'movafagh': 'موفق', 'omidvaram': 'امیدوارم', 'ishala': 'انشالله',
    'motasefane': 'متاسفانه', 'motasefam': 'متاسفم',
    'tabrik': 'تبریک',
    'salam': 'سلام', 'slm': 'سلام',
    'sobh': 'صبح', 'shab': 'شب', 'zohr': 'ظهر', 'asr': 'عصر',
    'faghat': 'فقط', 'kol': 'کل', 'kolan': 'کلاً', 'kolli': 'کلی',
    'kollan': 'کلاً', 'koloft': 'کلفت', 'barik': 'باریک',
    'keyfiat': 'کیفیت', 'keyfiatesh': 'کیفیتش', 'keyfiyat': 'کیفیت',
    'keyfiate': 'کیفیت', 'bi': 'بی',
    'inja': 'اینجا', 'oonja': 'اونجا', 'injori': 'اینجوری',
    'hichki': 'هیچکی', 'hichkodom': 'هیچکدوم',
    'chizi': 'چیزی', 'chize': 'چیز', 'chiz': 'چیز',
    'doroste': 'درسته', 'dorooste': 'درسته', 'dorost': 'درست',
    'ghalat': 'غلط', 'eshtebah': 'اشتباه', 'eshtebahi': 'اشتباهی',
    'sahi': 'صحیح',
    'tavajoh': 'توجه', 'darkhas': 'درخواست', 'darkhast': 'درخواست',
    'pasokh': 'پاسخ', 'javab': 'جواب',
}


def is_mostly_persian(text):
    fa_chars = len(re.findall(r'[\u0600-\u06FF]', text))
    en_chars = len(re.findall(r'[a-zA-Z]', text))
    return fa_chars >= en_chars


def resolve_ambiguous(token, text):
    if token not in ambiguous_words:
        return token
    if is_mostly_persian(text):
        return finglish_to_farsi.get(token, token)
    return token


def preprocess_final(comment):
    if not isinstance(comment, str):
        return ""

    original = comment

    # 1. حذف ایموجی
    comment = emoji.replace_emoji(comment, replace='')

    # 2. lowercase
    comment = comment.lower()

    # 3. نرمال‌سازی فارسی
    comment = normalizer.normalize(comment)

    # 4. حذف punctuation
    comment = punct_pattern.sub(' ', comment)

    # 5. توکن‌سازی
    tokens = comment.split()

    # 6. پردازش هر توکن
    result = []
    for t in tokens:
        if len(t) <= 1:
            continue
        if t in stopwords_fa:
            continue

        if re.fullmatch(r'[a-zA-Z]+', t):
            if t in ambiguous_words:
                resolved = resolve_ambiguous(t, original)
                if resolved != t:
                    result.append(resolved)
                continue

            if t in finglish_to_farsi:
                result.append(finglish_to_farsi[t])
            elif t in stopwords_en:
                continue
            else:
                result.append(t)
        else:
            result.append(t)

    return ' '.join(result)