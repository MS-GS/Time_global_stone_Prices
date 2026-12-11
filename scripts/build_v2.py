"""Build the Time Global Stone homepage design (v2) in Turkish, English and Arabic.

Run:  python scripts/build_v2.py
Writes the whole site into the repository root: /tr/, /en/, /ar/ (every page), index.html (language
chooser), sitemap.xml, robots.txt and 404.html. Shared files: assets/site.css, assets/site.js, img/.
Then copies only the files the website needs into deploy/ (and deploy.zip) for upload to Hostinger:
upload the CONTENTS of deploy/ into public_html.
To add a language, add an entry to LANGS and a block to T with the same keys.
"""
import json
import re
import shutil
import zipfile
from html import escape
from urllib.parse import quote
from pathlib import Path

from v2_products import FOLDER, PAGE, PRODUCT_TEXT
from v2_pages import ABOUT, APPLICATIONS, CONTACT, EXPORT, PACKAGING, PRODUCTION, SLUG

from v2_blog import ARTICLES, BLOG_PAGE, BLOG_SLUG

SLUG['blog'] = BLOG_SLUG
PAGE_TEXT = {'blog': BLOG_PAGE, 'packaging': PACKAGING, 'production': PRODUCTION, 'export': EXPORT, 'applications': APPLICATIONS, 'about': ABOUT, 'contact': CONTACT}

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT
# The site's real address. Canonical links, hreflang, sitemap, robots.txt and structured data use it.
BASE = 'https://timeglobalstone.com/'
DEPLOY = ROOT / 'deploy'
PHONE, PHONE_SHOW = '+905538559956', '+90 553 855 99 56'
WHATSAPP, WHATSAPP_SHOW = '905465305791', '+90 546 530 57 91'
INSTAGRAM = 'https://www.instagram.com/time_global_stone/'
LANGS = {'tr': ('Türkçe', 'ltr', 'tr-TR'), 'en': ('English', 'ltr', 'en-GB'), 'ar': ('العربية', 'rtl', 'ar')}
SIZES = ['1–2', '2–4', '4–6', '6–10']

# id, code, image, bulk density t/m³ (for the calculator), sizes, names {lang: (name, colour)}
PRODUCTS = [
    ('white-crystal', 'A-01', 'white-crystal.jpg', 1.6, SIZES, {'tr': ('White Kristal', 'Beyaz'), 'en': ('White Crystal', 'White'), 'ar': ('وايت كريستال', 'أبيض')}),
    ('black-storm', 'A-02', 'black-storm.jpg', 1.6, SIZES, {'tr': ('Black Storm', 'Siyah beyaz'), 'en': ('Black Storm', 'Black and white'), 'ar': ('بلاك ستورم', 'أسود وأبيض')}),
    ('maroon', 'A-03', 'maroon.jpg', 1.6, SIZES, {'tr': ('Maroon', 'Bordo'), 'en': ('Maroon', 'Burgundy'), 'ar': ('مارون', 'عنابي')}),
    ('granite', 'A-04', 'granite.jpg', 1.6, SIZES, {'tr': ('Granite', 'Gri benekli'), 'en': ('Granite', 'Speckled grey'), 'ar': ('غرانيت', 'رمادي منقّط')}),
    ('rainbow', 'A-05', 'rainbow.jpg', 1.6, SIZES, {'tr': ('Rainbow', 'Gökkuşağı tonları'), 'en': ('Rainbow', 'Banded multicolour'), 'ar': ('رينبو', 'متعدد الألوان')}),
    ('green-angel', 'A-06', 'green-angel.jpg', 1.6, SIZES, {'tr': ('Green Angel', 'Yeşil beyaz'), 'en': ('Green Angel', 'Green and white'), 'ar': ('جرين أنجل', 'أخضر وأبيض')}),
    ('basalt', 'A-07', 'basalt.jpg', 1.7, SIZES, {'tr': ('Bazalt', 'Siyah'), 'en': ('Basalt', 'Black'), 'ar': ('بازلت', 'أسود')}),
    ('pink', 'A-08', 'pink.jpg', 1.6, SIZES, {'tr': ('Pink', 'Pembe'), 'en': ('Pink', 'Pink'), 'ar': ('بينك', 'وردي')}),
    ('mix', 'A-09', 'mix.jpg', 1.6, SIZES, {'tr': ('Mix', 'Karışık renkler'), 'en': ('Mix', 'Mixed colours'), 'ar': ('ميكس', 'ألوان مشكّلة')}),
    ('river-pebble', 'A-10', 'river-pebble.jpg', 1.6, SIZES, {'tr': ('River Pebble', 'Dere çakılı'), 'en': ('River Pebble', 'Natural river tones'), 'ar': ('ريفر بيبل', 'ألوان نهرية طبيعية')}),
    ('ponza', 'A-11', 'ponza.jpg', 0.65, ['1–2'], {'tr': ('Ponza', 'Pomza taşı'), 'en': ('Ponza', 'Pumice'), 'ar': ('بونزا', 'حجر الخفاف')}),
]

T = {
'tr': dict(
    title='Time Global Stone | Bursa Doğal Çakıl Taşı Üreticisi ve Toptan Peyzaj Taşları',
    desc='Time Global Stone, Bursa’daki tesisinde yuvarlak ve parlatılmış doğal çakıl taşları üretir. Toptan peyzaj taşları, fabrikadan doğrudan satış, Türkiye geneline ve ihracata sevkiyat. Teklif isteyin.',
    preview='Tasarım önizlemesi: onayınız için hazırlanmıştır.',
    skip='İçeriğe geç', menu='Menü',
    nav=['Ana sayfa', 'Hakkımızda', 'Ürünlerimiz', 'Üretim tesisi', 'Ambalaj', 'Kullanım alanları', 'İhracat ve lojistik', 'Blog', 'İletişim'],
    navQuote='Teklif isteyin',
    kicker='Doğal çakıl taşı üreticisi · Bursa',
    h1='Doğal çakıl taşları, kendi tesisimizde üretiliyor.',
    lead='Time Global Stone, peyzaj ve dış mekânlar için yuvarlak, parlatılmış doğal taşlar üretir. Türkiye ve ihracat pazarları için doğrudan fabrikadan, toptan satın alın.',
    ctaProducts='Ürünleri inceleyin', ctaQuote='Teklif isteyin',
    facts=[('11', 'taş çeşidi'), ('1–10 cm', '4 standart boyut'), ('3', 'ambalaj seçeneği')],
    badgeTitle='Bursa’da üretim', badgeText='Marmara’nın merkezinde, fabrikadan doğrudan satış',
    aboutEyebrow='Hakkımızda', aboutTitle='Aracı değil, üreticiyiz.',
    about=['Doğal taşı Bursa’daki tesisimizde yuvarlatıyor, parlatıyor, eliyor ve paketliyoruz.',
           'Üretim, stok ve yükleme aynı yerde olduğu için kaliteyi biz kontrol ediyor; toptancılara, peyzaj firmalarına ve müteahhitlere kesintisiz tedarik sağlıyoruz.'],
    aboutPoints=['Kendi üretim tesisimiz', 'Toptan ve proje bazlı satış', 'Türkiye geneline ve ihracata sevkiyat', 'Fabrikadan doğrudan teslim alma'],
    prodEyebrow='Ürünlerimiz', prodTitle='Taş koleksiyonumuz',
    prodText='11 doğal taş çeşidi. Standart boyutlar 1–2, 2–4, 4–6 ve 6–10 cm.',
    prodLink='Detay ve teklif', sizesLabel='Boyutlar',
    plantEyebrow='Üretim tesisi', plantTitle='Tesisimizden üretim aşamaları',
    plantText='Tüm aşamalar Bursa’daki tesisimizde gerçekleşir. Bu alanlar kendi fotoğraf ve videolarınız için ayrılmıştır.',
    photoSoon='Tesis fotoğrafı', videoSoon='Üretim videosu',
    steps=[('Yuvarlatma ve parlatma', 'Taşlar, doğal rengi korunarak yuvarlatılır ve parlatılır.'),
           ('Eleme ve boylama', 'Her parti, standart boyutlara göre elenir ve ayrılır.'),
           ('Paketleme', '20 kg torba, Big Bag veya Gabion kafese doldurulur.'),
           ('Stok sahası', 'Hazır stok, büyük ve tekrarlayan siparişlerde zaman kazandırır.'),
           ('Yükleme ve sevkiyat', 'Tır ve konteyner yüklemesi doğrudan tesisten yapılır.')],
    videoTitle='Üretimi yakından izleyin', videoText='Tesisimizden kısa bir tanıtım videosu burada yer alacak.',
    packEyebrow='Ambalaj seçenekleri', packTitle='İhtiyacınıza uygun ambalaj',
    packText='Her ürün üç farklı ambalajla teslim edilebilir.',
    packs=[('20 kg', '20 kg torba', 'Elle taşınması kolay; perakende, bahçe merkezleri ve küçük projeler için ideal.', ['Paletli sevkiyat', 'Kuru ve düzenli depolama', 'Raf ve mağaza satışına uygun']),
           ('1.500 kg', 'Big Bag', 'Toplu siparişlerde en ekonomik seçenek. Forklift veya vinçle yüklenip boşaltılır.', ['Ton başına en düşük ambalaj maliyeti', 'Hızlı yükleme ve boşaltma', 'Şantiyede az elleçleme']),
           ('1.000 kg', 'Gabion kafes', 'Çelik kafes; istiflenebilir ve dış ortama dayanıklıdır.', ['Açık alanda depolama', 'Güvenli istifleme', 'Kafesle birlikte kullanılabilir'])],
    advEyebrow='Neden biz', advTitle='Üretimden teslimata tek muhatap',
    adv=[('Doğrudan fabrikadan', 'Aracı yok: fiyat, stok ve yüklemede doğrudan üreticiyle çalışırsınız.'),
         ('Kesintisiz tedarik', 'Üretim ve stok aynı yerde; büyük ve tekrarlayan siparişler zamanında.'),
         ('İstikrarlı kalite', 'Boyutuna göre elenir ve paketlemeden önce kontrol edilir.'),
         ('Rekabetçi fiyat', 'Fabrika fiyatları ve Bursa’nın konumu teslim maliyetinizi düşürür.')],
    expEyebrow='İhracat ve lojistik', expTitle='Türkiye geneline ve dünyaya sevkiyat',
    expText='Bursa’daki tesisimiz Marmara Bölgesi’nin merkezinde; İstanbul, Kocaeli ve Gemlik ile Bandırma limanlarına yakın. Daha kısa kara nakliyesi, daha düşük taşıma maliyeti ve ihracat için hızlı konteyner yüklemesi.',
    expList=['Toptan satış ve proje bazlı tedarik', 'Türkiye geneline tırla teslimat', 'İhracat için konteyner yükleme (en az 27 ton)', 'Fabrikadan doğrudan teslim alma', 'İhracat evrakı ve lojistik desteği'],
    map=dict(bursa='Bursa · tesis', ist='İstanbul', koc='Kocaeli', gem='Gemlik limanı', ban='Bandırma limanı', sea='Marmara Denizi'),
    mapLegend=['Üretim tesisi', 'Liman ve büyük pazarlar'],
    appEyebrow='Kullanım alanları', appTitle='Taşlarımız nerede kullanılır?',
    apps=['Bahçe peyzajı', 'Dış mekân tasarımı', 'Villa ve konut projeleri', 'Otel ve ticari alanlar', 'Yürüyüş yolları', 'Gabion uygulamaları', 'Saksı ve bitki dekorasyonu', 'Havuz çevresi düzenlemesi', 'Mimari dekorasyon'],
    calcTitle='Ne kadar taşa ihtiyacınız var?', calcText='Alanı ve katman kalınlığını girin, yaklaşık miktarı hesaplayalım.',
    cArea='Alan (m²)', cDepth='Katman kalınlığı (cm)', cStone='Taş türü',
    calcTonnes='Yaklaşık {t} ton', calcKg='{kg} kg',
    calcNote='Tahmini bir hesaplamadır. Gerçek ağırlık taşın türüne, boyutuna ve serilme şekline göre değişir.',
    calcBtn='Bu miktar için teklif isteyin',
    qEyebrow='Teklif isteyin', qTitle='Fiyat teklifi alın',
    qText='Ürün, boyut, ambalaj ve miktarı yazın. Bir talepte birden fazla ürün ekleyebilirsiniz.',
    lProduct='Ürün', lSize='Boyut', lPacking='Ambalaj', lTonnes='Miktar (ton)', remove='Kaldır', addLine='+ Başka ürün ekle',
    packOptions=['20 kg torba', 'Big Bag (1.500 kg)', 'Gabion kafes (1.000 kg)'],
    you='İletişim bilgileriniz',
    fName='Ad soyad', fCompany='Firma adı', fPhone='Telefon / WhatsApp', fEmail='E-posta', fCountry='Ülke ve şehir', fDelivery='Teslimat adresi veya varış limanı', fNotes='Ek notlar',
    consent='<a href="#kvkk">KVKK aydınlatma metnini</a> okudum; bilgilerimin teklif için kullanılmasını kabul ediyorum.',
    send='Talebi WhatsApp ile gönder', formNote='Talebiniz, gönderilmeye hazır şekilde WhatsApp’ta açılır.',
    needQty='Lütfen her ürün için miktarı ton olarak yazın.',
    msgHello='Merhaba Time Global Stone, aşağıdaki ürünler için fiyat teklifi rica ediyorum:',
    blogEyebrow='Blog', blogTitle='Rehberler ve bilgiler', blogSoon='Yakında',
    posts=[('Rehber', 'Metrekare başına kaç kg dekoratif taş gerekir?'), ('Seçim', 'Bahçe için en iyi doğal taşlar hangileri?'), ('Bilgi', 'Gabion taşı nedir, nerede kullanılır?')],
    cEyebrow='İletişim', cTitle='Fabrikayla doğrudan konuşun',
    cText='Arayın, WhatsApp’tan yazın veya tesisimizi ziyaret edin.',
    cPhone='Telefon', cWhatsApp='WhatsApp', cEmail='E-posta', cEmailVal='Eklenecek', cAddress='Adres', cAddressVal='Bursa, Türkiye (tam adres eklenecek)', cInstagram='Instagram',
    fAbout='Bursa’da doğal çakıl taşı üretimi. Toptan satış, Türkiye geneline ve ihracata sevkiyat.',
    fLinks='Sayfalar', fLegal='Yasal', legal=['KVKK aydınlatma metni', 'Gizlilik politikası', 'Çerez politikası'],
    rights='© 2026 Time Global Stone. Tüm hakları saklıdır.', made='Bursa, Türkiye',
    waLabel='WhatsApp ile yazın',
),
'en': dict(
    title='Time Global Stone | Natural Pebble Stone Manufacturer in Bursa, Turkey',
    desc='Time Global Stone produces round, tumbled natural pebbles at its own plant in Bursa, Turkey. Wholesale landscaping pebbles, factory-direct supply, delivery across Turkey and export. Request a quote.',
    preview='Design preview, prepared for your approval.',
    skip='Skip to content', menu='Menu',
    nav=['Home', 'About us', 'Products', 'Production', 'Packaging', 'Applications', 'Export & logistics', 'Blog', 'Contact'],
    navQuote='Request a quote',
    kicker='Natural pebble manufacturer · Bursa, Turkey',
    h1='Natural pebbles, produced at our own plant.',
    lead='Time Global Stone produces round, polished natural stone for landscaping and outdoor spaces. Buy direct from the factory, in bulk, for Turkey and export markets.',
    ctaProducts='View products', ctaQuote='Request a quote',
    facts=[('11', 'stone types'), ('1–10 cm', '4 standard sizes'), ('3', 'packing options')],
    badgeTitle='Made in Bursa', badgeText='At the heart of the Marmara region, sold factory-direct',
    aboutEyebrow='About us', aboutTitle='A producer, not a reseller.',
    about=['We tumble, polish, screen and pack natural stone at our plant in Bursa.',
           'Because production, stock and loading happen in one place, we control quality and keep supply steady for wholesalers, landscapers and contractors.'],
    aboutPoints=['Our own production plant', 'Wholesale and project supply', 'Delivery across Turkey and export', 'Collection direct from the factory'],
    prodEyebrow='Products', prodTitle='Our stone collection',
    prodText='11 natural stones. Standard sizes 1–2, 2–4, 4–6 and 6–10 cm.',
    prodLink='Details & quote', sizesLabel='Sizes',
    plantEyebrow='Production plant', plantTitle='Inside our production plant',
    plantText='Every stage happens at our plant in Bursa. These spaces are reserved for your own photos and videos.',
    photoSoon='Factory photo', videoSoon='Production video',
    steps=[('Tumbling & polishing', 'Stones are rounded and polished while keeping their natural colour.'),
           ('Screening & sorting', 'Every batch is screened and graded to standard sizes.'),
           ('Packing', 'Filled into 20 kg bags, Big Bags or gabion cages.'),
           ('Stock yard', 'Ready stock saves time on large and repeat orders.'),
           ('Loading & shipping', 'Trucks and containers are loaded directly at the plant.')],
    videoTitle='See production up close', videoText='A short video from our plant will go here.',
    packEyebrow='Packing options', packTitle='Packed the way you need it',
    packText='Every stone can be delivered in three types of packing.',
    packs=[('20 kg', '20 kg bags', 'Easy to carry by hand. Ideal for retail, garden centres and small projects.', ['Shipped on pallets', 'Clean, dry storage', 'Ready for shelves and shops']),
           ('1,500 kg', 'Big Bag', 'The most economical option for bulk orders. Loaded and unloaded by forklift or crane.', ['Lowest packing cost per tonne', 'Fast loading and unloading', 'Less handling on site']),
           ('1,000 kg', 'Gabion cage', 'A steel cage that stacks safely and stands up to the weather.', ['Outdoor storage', 'Safe stacking', 'The cage can be used on site'])],
    advEyebrow='Why us', advTitle='One partner from production to delivery',
    adv=[('Direct from the factory', 'No middlemen: you deal with the producer on price, stock and loading.'),
         ('Steady supply', 'Production and stock in one place keep large and repeat orders on schedule.'),
         ('Consistent quality', 'Screened to size and checked before packing.'),
         ('Competitive prices', 'Factory prices and Bursa’s location keep your delivered cost down.')],
    expEyebrow='Export & logistics', expTitle='Shipping across Turkey and worldwide',
    expText='Our plant in Bursa sits at the heart of the Marmara region, close to Istanbul, Kocaeli and the ports of Gemlik and Bandırma. That means shorter trucking, lower transport costs and fast container loading for export.',
    expList=['Wholesale and project-based supply', 'Truck delivery across Turkey', 'Container loading for export (min. 27 tonnes)', 'Collection direct from the factory', 'Export documents and logistics support'],
    map=dict(bursa='Bursa · plant', ist='Istanbul', koc='Kocaeli', gem='Gemlik port', ban='Bandırma port', sea='Sea of Marmara'),
    mapLegend=['Production plant', 'Ports and key markets'],
    appEyebrow='Applications', appTitle='Where our stones are used',
    apps=['Garden landscaping', 'Outdoor design', 'Villas and residential projects', 'Hotels and commercial sites', 'Walkways and paths', 'Gabion applications', 'Planters and pots', 'Around swimming pools', 'Architectural decoration'],
    calcTitle='How much stone do you need?', calcText='Enter the area and layer depth to get an approximate quantity.',
    cArea='Area (m²)', cDepth='Layer depth (cm)', cStone='Stone type',
    calcTonnes='About {t} tonnes', calcKg='{kg} kg',
    calcNote='This is an estimate. The actual weight depends on the stone, its size and how it is laid.',
    calcBtn='Request a quote for this amount',
    qEyebrow='Request a quote', qTitle='Get a price quote',
    qText='Tell us the product, size, packing and quantity. You can add several products to one request.',
    lProduct='Product', lSize='Size', lPacking='Packing', lTonnes='Quantity (t)', remove='Remove', addLine='+ Add another product',
    packOptions=['20 kg bags', 'Big Bag (1,500 kg)', 'Gabion cage (1,000 kg)'],
    you='Your details',
    fName='Full name', fCompany='Company name', fPhone='Phone / WhatsApp', fEmail='Email', fCountry='Country and city', fDelivery='Delivery address or destination port', fNotes='Additional notes',
    consent='I have read the <a href="#kvkk">privacy notice (KVKK)</a> and agree that my details are used to prepare a quote.',
    send='Send request via WhatsApp', formNote='Your request opens in WhatsApp, ready to send.',
    needQty='Please enter a quantity in tonnes for each product.',
    msgHello='Hello Time Global Stone, I would like a price quote for:',
    blogEyebrow='Blog', blogTitle='Guides and insights', blogSoon='Coming soon',
    posts=[('Guide', 'How many kilograms of decorative stone per square metre?'), ('Choosing', 'Which natural stones are best for gardens?'), ('Explainer', 'What are gabion stones and where are they used?')],
    cEyebrow='Contact', cTitle='Talk directly to the factory',
    cText='Call us, message us on WhatsApp or visit our plant.',
    cPhone='Phone', cWhatsApp='WhatsApp', cEmail='Email', cEmailVal='To be added', cAddress='Address', cAddressVal='Bursa, Turkey (full address to be added)', cInstagram='Instagram',
    fAbout='Natural pebble production in Bursa. Wholesale supply, delivery across Turkey and export.',
    fLinks='Pages', fLegal='Legal', legal=['KVKK privacy notice', 'Privacy policy', 'Cookie policy'],
    rights='© 2026 Time Global Stone. All rights reserved.', made='Bursa, Turkey',
    waLabel='Message us on WhatsApp',
),
'ar': dict(
    title='تايم غلوبال ستون | مصنع الأحجار الطبيعية المستديرة في بورصة، تركيا',
    desc='تنتج تايم غلوبال ستون أحجاراً طبيعية مستديرة ومصقولة في مصنعها في بورصة. أحجار تنسيق الحدائق بالجملة، مباشرة من المصنع، مع الشحن داخل تركيا والتصدير. اطلب عرض سعر.',
    preview='نموذج تصميم أولي معدّ لموافقتكم.',
    skip='انتقل إلى المحتوى', menu='القائمة',
    nav=['الرئيسية', 'من نحن', 'منتجاتنا', 'منشأة الإنتاج', 'التعبئة والتغليف', 'مجالات الاستخدام', 'التصدير واللوجستيات', 'المدونة', 'اتصل بنا'],
    navQuote='اطلب عرض سعر',
    kicker='مصنع أحجار طبيعية مستديرة · بورصة',
    h1='أحجار طبيعية مستديرة، من إنتاج مصنعنا.',
    lead='تنتج تايم غلوبال ستون أحجاراً طبيعية مستديرة ومصقولة لتنسيق الحدائق والمساحات الخارجية. اشترِ مباشرة من المصنع وبالجملة، للسوق التركي وأسواق التصدير.',
    ctaProducts='تصفّح المنتجات', ctaQuote='اطلب عرض سعر',
    facts=[('11', 'نوعاً من الأحجار'), ('1–10 سم', '4 مقاسات قياسية'), ('3', 'خيارات للتعبئة')],
    badgeTitle='إنتاج في بورصة', badgeText='في قلب منطقة مرمرة، والبيع مباشرة من المصنع',
    aboutEyebrow='من نحن', aboutTitle='نحن مصنع، لا وسيط.',
    about=['نقوم بتدوير الأحجار الطبيعية وصقلها وغربلتها وتعبئتها في منشأتنا في بورصة.',
           'ولأن الإنتاج والتخزين والتحميل تتم في مكان واحد، نتحكم بالجودة ونضمن توريداً مستمراً لتجار الجملة وشركات تنسيق الحدائق والمقاولين.'],
    aboutPoints=['منشأة إنتاج خاصة بنا', 'بيع بالجملة وتوريد للمشاريع', 'شحن داخل تركيا وتصدير', 'استلام مباشر من المصنع'],
    prodEyebrow='منتجاتنا', prodTitle='مجموعة أحجارنا',
    prodText='11 نوعاً من الأحجار الطبيعية بمقاسات قياسية 1–2 و2–4 و4–6 و6–10 سم.',
    prodLink='التفاصيل وعرض السعر', sizesLabel='المقاسات',
    plantEyebrow='منشأة الإنتاج', plantTitle='داخل منشأة الإنتاج',
    plantText='تتم جميع المراحل في منشأتنا في بورصة. هذه المساحات مخصصة لصوركم ومقاطع الفيديو الخاصة بكم.',
    photoSoon='صورة المصنع', videoSoon='فيديو الإنتاج',
    steps=[('التدوير والصقل', 'تُدوَّر الأحجار وتُصقل مع الحفاظ على لونها الطبيعي.'),
           ('الغربلة والفرز', 'تُغربل كل دفعة وتُفرز حسب المقاسات القياسية.'),
           ('التعبئة والتغليف', 'تُعبأ في أكياس 20 كغ أو أكياس بيغ باغ أو سلال Gabion.'),
           ('ساحات التخزين', 'المخزون الجاهز يوفّر الوقت في الطلبات الكبيرة والمتكررة.'),
           ('التحميل والشحن', 'تُحمَّل الشاحنات والحاويات مباشرة في المنشأة.')],
    videoTitle='شاهد الإنتاج عن قرب', videoText='سيُعرض هنا فيديو قصير من منشأتنا.',
    packEyebrow='خيارات التعبئة والتغليف', packTitle='تعبئة تناسب احتياجك',
    packText='يمكن توريد كل منتج بثلاثة خيارات للتعبئة.',
    packs=[('20 كغ', 'أكياس 20 كغ', 'سهلة الحمل يدوياً، مثالية لمحلات التجزئة ومشاتل الحدائق والمشاريع الصغيرة.', ['شحن على منصات', 'تخزين نظيف وجاف', 'مناسبة للعرض في المتاجر']),
           ('1,500 كغ', 'بيغ باغ', 'الخيار الأوفر للطلبات بالجملة. تُحمَّل وتُفرَّغ بالرافعة الشوكية أو الرافعة.', ['أقل تكلفة تعبئة للطن', 'تحميل وتفريغ سريع', 'مناولة أقل في الموقع']),
           ('1,000 كغ', 'سلال Gabion', 'سلال فولاذية قابلة للرص ومقاومة للعوامل الجوية.', ['تخزين في الهواء الطلق', 'رص آمن', 'يمكن استخدام السلة في الموقع'])],
    advEyebrow='لماذا نحن', advTitle='شريك واحد من الإنتاج حتى التسليم',
    adv=[('مباشرة من المصنع', 'بلا وسطاء: تتعامل مع المنتج مباشرة في السعر والمخزون والتحميل.'),
         ('توريد مستمر', 'الإنتاج والمخزون في مكان واحد، فتُسلَّم الطلبات الكبيرة والمتكررة في موعدها.'),
         ('جودة ثابتة', 'تُغربل الأحجار حسب المقاس وتُفحص قبل التعبئة.'),
         ('أسعار تنافسية', 'أسعار المصنع وموقع بورصة يخفّضان تكلفة التسليم عليك.')],
    expEyebrow='التصدير والخدمات اللوجستية', expTitle='الشحن داخل تركيا وإلى العالم',
    expText='تقع منشأتنا في بورصة في قلب منطقة مرمرة، بالقرب من إسطنبول وكوجالي وميناءي جملك وباندرما. وهذا يعني نقلاً برياً أقصر وتكاليف شحن أقل وتحميلاً سريعاً للحاويات للتصدير.',
    expList=['البيع بالجملة والتوريد للمشاريع', 'التوصيل بالشاحنات إلى جميع أنحاء تركيا', 'تحميل الحاويات للتصدير (الحد الأدنى 27 طناً)', 'الاستلام مباشرة من المصنع', 'دعم مستندات التصدير والخدمات اللوجستية'],
    map=dict(bursa='بورصة · المصنع', ist='إسطنبول', koc='كوجالي', gem='ميناء جملك', ban='ميناء باندرما', sea='بحر مرمرة'),
    mapLegend=['منشأة الإنتاج', 'الموانئ والأسواق الرئيسية'],
    appEyebrow='مجالات الاستخدام', appTitle='أين تُستخدم أحجارنا؟',
    apps=['تنسيق الحدائق', 'تصميم المساحات الخارجية', 'مشاريع الفلل والمجمعات السكنية', 'الفنادق والمنشآت التجارية', 'ممرات المشاة', 'تطبيقات سلال Gabion', 'تزيين الأحواض والأصص', 'محيط أحواض السباحة', 'الديكور والتصميم المعماري'],
    calcTitle='كم تحتاج من الأحجار؟', calcText='أدخل المساحة وسماكة الطبقة لنحسب الكمية التقريبية.',
    cArea='المساحة (م²)', cDepth='سماكة الطبقة (سم)', cStone='نوع الحجر',
    calcTonnes='حوالي {t} طن', calcKg='{kg} كغ',
    calcNote='النتيجة تقديرية. يختلف الوزن الفعلي حسب نوع الحجر ومقاسه وطريقة فرده.',
    calcBtn='اطلب عرض سعر لهذه الكمية',
    qEyebrow='اطلب عرض سعر', qTitle='احصل على عرض سعر',
    qText='اكتب المنتج والمقاس وطريقة التعبئة والكمية. يمكنك إضافة أكثر من منتج في طلب واحد.',
    lProduct='المنتج', lSize='المقاس', lPacking='التعبئة', lTonnes='الكمية (طن)', remove='حذف', addLine='+ أضف منتجاً آخر',
    packOptions=['أكياس 20 كغ', 'بيغ باغ (1,500 كغ)', 'سلال Gabion (1,000 كغ)'],
    you='بيانات التواصل',
    fName='الاسم الكامل', fCompany='اسم الشركة', fPhone='الهاتف / واتساب', fEmail='البريد الإلكتروني', fCountry='الدولة والمدينة', fDelivery='عنوان التسليم أو ميناء الوصول', fNotes='ملاحظات إضافية',
    consent='اطّلعت على <a href="#kvkk">إشعار حماية البيانات (KVKK)</a> وأوافق على استخدام بياناتي لإعداد عرض السعر.',
    send='أرسل الطلب عبر واتساب', formNote='يُفتح طلبك في واتساب جاهزاً للإرسال.',
    needQty='يرجى إدخال الكمية بالطن لكل منتج.',
    msgHello='مرحباً تايم غلوبال ستون، أرغب في عرض سعر للمنتجات التالية:',
    blogEyebrow='المدونة', blogTitle='أدلة ومقالات', blogSoon='قريباً',
    posts=[('دليل', 'كم كيلوغراماً من أحجار الزينة نحتاج لكل متر مربع؟'), ('اختيار', 'ما أفضل أنواع الأحجار الطبيعية لتزيين الحدائق؟'), ('تعريف', 'ما هي أحجار Gabion وأين تُستخدم؟')],
    cEyebrow='اتصل بنا', cTitle='تواصل مباشرة مع المصنع',
    cText='اتصل بنا أو راسلنا عبر واتساب أو زر منشأتنا.',
    cPhone='الهاتف', cWhatsApp='واتساب', cEmail='البريد الإلكتروني', cEmailVal='سيُضاف لاحقاً', cAddress='العنوان', cAddressVal='بورصة، تركيا (سيُضاف العنوان الكامل)', cInstagram='إنستغرام',
    fAbout='إنتاج الأحجار الطبيعية المستديرة في بورصة. بيع بالجملة وشحن داخل تركيا وتصدير.',
    fLinks='الصفحات', fLegal='قانوني', legal=['إشعار حماية البيانات KVKK', 'سياسة الخصوصية', 'سياسة ملفات تعريف الارتباط'],
    rights='© 2026 تايم غلوبال ستون. جميع الحقوق محفوظة.', made='بورصة، تركيا',
    waLabel='راسلنا عبر واتساب',
),
}

SECTIONS = ['top', 'about', 'products', 'production', 'packaging', 'applications', 'export', 'blog', 'contact']
MARK = ('<svg viewBox="0 0 606 640" aria-hidden="true"><path d="M12 132H350V627H218V242H12Z" fill="currentColor"/>'
        '<rect x="366" y="10" width="228" height="112" fill="#b00604"/></svg>')
ICON = lambda name, root='../': f'<svg viewBox="0 0 16 16" aria-hidden="true" fill="currentColor"><use href="#{name}"></use></svg>'
# The three icons the pages use, copied into every page so they also show when the site is opened from disk.
_SPRITE_SRC = (Path(__file__).resolve().parent.parent / 'assets' / 'icons' / 'social.svg').read_text(encoding='utf-8')
SPRITE = ('<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">'
          + ''.join(re.search(r'<symbol[^>]*id="%s".*?</symbol>' % n, _SPRITE_SRC, re.S).group(0) for n in ('whatsapp', 'instagram', 'telephone-fill'))
          + '</svg>')
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="9" r="2.5"/></svg>'
CAMERA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h3l2-3h6l2 3h3v13H4Z"/><circle cx="12" cy="13" r="4"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>'
PACK_ICONS = [
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M9 7h14l2 5v14a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V12Z"/><path d="M7 12h18M13 17h6"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M6 11h20v15a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2Z"/><path d="M10 11V6m12 5V6M10 6c0 3 4 3 4 5m8-5c0 3-4 3-4 5"/></svg>',
    '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 10 16 5l11 5v12l-11 5-11-5Z"/><path d="m5 10 11 5 11-5M16 15v12M10.5 7.5v12.5M21.5 7.5v12.5M5 16l11 5 11-5"/></svg>',
]


def e(s):
    return escape(s, quote=True)


def map_svg(m):
    pts = {'ist': (292, 70), 'koc': (372, 104), 'gem': (240, 156), 'ban': (98, 160), 'bursa': (262, 214)}
    lines = ''.join(f'<line x1="262" y1="214" x2="{x}" y2="{y}" stroke="#9fb0c9" stroke-width="1.2" stroke-dasharray="4 5"/>' for k, (x, y) in pts.items() if k != 'bursa')
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#9fb0c9"/><text x="{x}" y="{y - 12}" text-anchor="middle" fill="#c9d2e0" font-size="13">{e(m[k])}</text>' for k, (x, y) in pts.items() if k != 'bursa')
    bx, by = pts['bursa']
    return (f'<svg class="map" viewBox="0 0 420 260" role="img" aria-label="{e(m["bursa"])}">'
            '<path d="M48 128C90 92 190 86 300 96c40 4 74 14 84 30 8 14-12 26-40 30-80 12-170 18-262 10-34-3-58-18-34-38Z" fill="#ffffff0d" stroke="#ffffff22"/>'
            f'<text x="180" y="116" text-anchor="middle" fill="#6f7f99" font-size="12" font-style="italic">{e(m["sea"])}</text>'
            f'{lines}{dots}<circle cx="{bx}" cy="{by}" r="16" fill="#ffffff1f"/><circle cx="{bx}" cy="{by}" r="7" fill="#fff"/>'
            f'<text x="{bx}" y="{by + 32}" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">{e(m["bursa"])}</text></svg>')

LOGO = f'<span class="logo-text"><span>TIME <b>GLOBAL</b></span><small>STONE</small></span>'


def head(lang, title, desc, url, alt_urls, root, ld_list, preload=None, og_image=None):
    """<head> shared by every page. root: relative path from the page to the site root."""
    t = T[lang]
    locale = LANGS[lang][2]
    alternates = ''.join(f'\n  <link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alt_urls.items())
    alternates += f'\n  <link rel="alternate" hreflang="x-default" href="{alt_urls["en"]}">'
    fonts = 'family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800' + ('&family=Noto+Sans+Arabic:wght@400;500;600;700;800' if lang == 'ar' else '')
    lds = ''.join(f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' for ld in ld_list)
    pre = f'\n  <link rel="preload" as="image" href="{preload}">' if preload else ''
    return f"""<!doctype html>
<html lang="{lang}" dir="{LANGS[lang][1]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#0d1626">
  <link rel="canonical" href="{url}">{alternates}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Time Global Stone">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og_image or BASE + 'img/hero.jpg'}">
  <meta property="og:locale" content="{locale.replace('-', '_')}">
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{root}assets/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}assets/site.css?v=10">{pre}{lds}
</head>
<body>"""


def nav_href(lang, home, section):
    """Menu target: its own page for packaging/production, otherwise a homepage section."""
    return f'{home}{SLUG[section][lang]}/' if section in SLUG else f'{home}#{section}'


def header(lang, root, home, lang_urls, current=None):
    """Skip link, preview bar and site header. home: '' on the homepage, else the relative path to it."""
    t = T[lang]
    nav = ''.join(f'<a href="{nav_href(lang, home, s)}"' + (' aria-current="page"' if s == current else '') + f'>{e(n)}</a>' for s, n in zip(SECTIONS, t['nav']))
    langs = ''.join(f'<a href="{u}" hreflang="{l}" lang="{l}"' + (' aria-current="true"' if l == lang else '') + f'>{l.upper()}</a>' for l, u in lang_urls.items())
    return f"""  {SPRITE}
  <a class="skip" href="#main">{e(t["skip"])}</a>
  <header class="header" id="top">
    <div class="wrap header-row">
      <a class="logo" href="{home or '#top'}" aria-label="Time Global Stone">{MARK}{LOGO}</a>
      <nav class="nav" id="nav" aria-label="{e(t["menu"])}">{nav}</nav>
      <div class="header-tools">
        <div class="lang" aria-label="Language">{langs}</div>
        <a class="btn btn-navy btn-sm" href="{home}#quote">{e(t["navQuote"])}</a>
        <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="nav" aria-label="{e(t["menu"])}"><span></span><span></span><span></span></button>
      </div>
    </div>
  </header>"""


def footer(lang, home, root, data):
    t = T[lang]
    pages = ''.join(f'<li><a href="{nav_href(lang, home, s)}">{e(n)}</a></li>' for s, n in list(zip(SECTIONS, t['nav']))[1:])
    legal = ''.join(f'<li><a href="{home}{SLUG["contact"][lang]}/#kvkk">{e(x)}</a></li>' for x in t['legal'])
    return f"""  <footer class="footer">
    <div class="wrap">
      <div class="footer-top">
        <div><a class="logo" href="{home or '#top'}" aria-label="Time Global Stone">{MARK}{LOGO}</a><p>{e(t["fAbout"])}</p></div>
        <div><h3>{e(t["fLinks"])}</h3><ul>{pages}</ul></div>
        <div><h3>{e(t["fLegal"])}</h3><ul>{legal}</ul></div>
      </div>
      <div class="footer-bottom"><span>{e(t["rights"])}</span><span>{e(t["made"])}</span></div>
    </div>
  </footer>

  <a class="wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="{e(t["waLabel"])}" data-track="whatsapp">{ICON("whatsapp", root)}</a>
  <script>window.TGS = {json.dumps(data, ensure_ascii=False)};</script>
  <script src="{root}assets/site.js?v=10" defer></script>
</body>
</html>
"""


def card(prod, lang, href, img_root):
    pid, code, img, _, sizes, names = prod
    t = T[lang]
    name, colour = names[lang]
    return (f'<article class="product" id="p-{pid}"><a class="product-img" href="{href}" tabindex="-1" aria-hidden="true"><img src="{img_root}{img}" alt="" loading="lazy" width="380" height="418"></a>'
            f'<div class="product-body"><span class="product-code">{code}</span><h3><a href="{href}">{e(name)}</a></h3><span class="product-colour">{e(colour)}</span>'
            f'<span class="product-sizes">{e(t["sizesLabel"])}: <bdi dir="ltr">{" · ".join(sizes)} cm</bdi></span>'
            f'<a class="product-link" href="{href}">{e(t["prodLink"])} <span class="arrow" aria-hidden="true">→</span></a></div></article>')


def product_page(lang, prod):
    pid, code, img, density, sizes, names = prod
    t, pt, x = T[lang], PAGE[lang], PRODUCT_TEXT[pid]
    name, colour = names[lang]
    root, home = '../../../', '../../'
    url = f'{BASE}{lang}/{FOLDER[lang]}/{pid}/'
    alt = {l: f'{BASE}{l}/{FOLDER[l]}/{pid}/' for l in LANGS}
    rel = {l: f'{root}{l}/{FOLDER[l]}/{pid}/' for l in LANGS}
    desc = x[lang]
    title = pt['seoTitle'].format(name=name, colour=colour)
    img_url = f'{BASE}img/{img}'
    ld_product = {
        '@context': 'https://schema.org', '@type': 'Product', 'name': name, 'sku': code, 'image': img_url,
        'description': desc, 'category': 'Natural decorative pebbles', 'url': url,
        'brand': {'@type': 'Brand', 'name': 'Time Global Stone'},
        'manufacturer': {'@type': 'Organization', 'name': 'Time Global Stone', 'url': f'{BASE}{lang}/'},
    }
    ld_crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': pt['crumbs'][0], 'item': f'{BASE}{lang}/'},
        {'@type': 'ListItem', 'position': 2, 'name': pt['crumbs'][1], 'item': f'{BASE}{lang}/#products'},
        {'@type': 'ListItem', 'position': 3, 'name': name, 'item': url}]}
    shape = x.get('shape', {}).get(lang, pt['shape'])
    surface = x.get('surface', {}).get(lang, pt['surface'])
    props = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in [
        (pt['pColour'], colour), (pt['pShape'], shape), (pt['pSurface'], surface), (pt['pOrigin'], pt['origin']), (pt['pMade'], pt['made'])])
    size_chips = ''.join(f'<li dir="ltr">{s_} cm</li>' for s_ in sizes)
    pack_chips = ''.join(f'<li>{e(o)}</li>' for o in t['packOptions'])
    uses = ''.join(f'<div class="app"><span>{n + 1:02d}</span>{e(t["apps"][u])}</div>' for n, u in enumerate(x['uses']))
    examples = ''.join(f'<div class="example"><span class="ph">{CAMERA}{e(pt["examplePh"])}</span></div>' for _ in range(3))
    by_id = {q[0]: q for q in PRODUCTS}
    similar = ''.join(card(by_id[sid], lang, f'../{sid}/', f'{root}img/') for sid in x['similar'])
    wa = f'https://wa.me/{WHATSAPP}?text=' + quote(pt['waText'].format(name=name, code=code))
    data = {'lang': lang, 'locale': LANGS[lang][2], 'whatsapp': WHATSAPP}
    return f"""{head(lang, title, desc, url, alt, root, [ld_product, ld_crumbs], f'{root}img/{img}', img_url)}
{header(lang, root, home, rel)}

  <main id="main">
    <section class="pd">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{e(pt["crumbs"][0])}</a><span aria-hidden="true">/</span><a href="{home}#products">{e(pt["crumbs"][1])}</a><span aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>
        <div class="pd-grid">
          <figure class="pd-media"><img src="{root}img/{img}" alt="{e(name)} — {e(colour)}" width="760" height="1012" fetchpriority="high"><figcaption>{e(pt["photoNote"])}</figcaption></figure>
          <div class="pd-info">
            <span class="product-code">{code}</span>
            <h1>{e(name)}</h1>
            <p class="pd-colour">{e(colour)}</p>
            <p class="pd-desc">{e(desc)}</p>
            <div class="pd-ctas"><a class="btn btn-navy" href="{home}?product={pid}#quote">{e(pt["quote"])}</a><a class="btn btn-line" href="{wa}" target="_blank" rel="noopener" data-track="whatsapp">{ICON("whatsapp", root)} {e(pt["whatsapp"])}</a></div>
            <h2 class="pd-h">{e(pt["sizes"])}</h2>
            <ul class="chips">{size_chips}</ul>
            <p class="pd-note">{e(pt["sizesNote"])}</p>
            <h2 class="pd-h">{e(pt["packing"])}</h2>
            <ul class="chips">{pack_chips}</ul>
            <h2 class="pd-h">{e(pt["props"])}</h2>
            <dl class="props">{props}</dl>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(name)}</p><h2>{e(pt["uses"])}</h2></div></div>
        <div class="apps">{uses}</div>
        <h2 class="pd-sub">{e(pt["examples"])}</h2>
        <div class="examples">{examples}</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(pt["similar"])}</h2></div><a class="btn btn-line" href="{home}#products">{e(pt["allProducts"])}</a></div>
        <div class="products">{similar}</div>
      </div>
    </section>
  </main>

{footer(lang, home, root, data)}"""


def ph(label):
    return f'<span class="ph">{CAMERA}{e(label)}</span>'


def info_page(lang, key, body, ld_extra=None, extra_data=None):
    """Shared frame for the inner pages at /<lang>/<slug>/."""
    x = PAGE_TEXT[key][lang]
    root, home = '../../', '../'
    url = f'{BASE}{lang}/{SLUG[key][lang]}/'
    alt = {l: f'{BASE}{l}/{SLUG[key][l]}/' for l in LANGS}
    rel = {l: f'{root}{l}/{SLUG[key][l]}/' for l in LANGS}
    crumbs = PAGE[lang]['crumbs'][0]
    name = T[lang]['nav'][SECTIONS.index(key)]
    ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': crumbs, 'item': f'{BASE}{lang}/'},
        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': url}]}
    wa = f'https://wa.me/{WHATSAPP}?text=' + quote(x.get('waText', CONTACT[lang]['waText']))
    data = {'lang': lang, 'locale': LANGS[lang][2], 'whatsapp': WHATSAPP, **(extra_data or {})}
    return f"""{head(lang, x['title'], x['desc'], url, alt, root, [ld] + (ld_extra or []))}
{header(lang, root, home, rel, key)}

  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{e(crumbs)}</a><span aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>
        <p class="kicker">{e(x['kicker'])}</p>
        <h1>{e(x['h1'])}</h1>
        <p class="hero-lead">{e(x['lead'])}</p>
        <div class="hero-ctas"><a class="btn btn-navy" href="{home}#quote">{e(x['cta'])}</a><a class="btn btn-line" href="{wa}" target="_blank" rel="noopener" data-track="whatsapp">{ICON("whatsapp", root)} {e(x.get('ctaWa', CONTACT[lang]['ctaWa']))}</a></div>
      </div>
    </section>
{body}
  </main>

{footer(lang, home, root, data)}"""


def packaging_page(lang):
    x, t = PACKAGING[lang], T[lang]
    lb = x['labels']
    opts = ''
    for i, o in enumerate(x['options']):
        facts = ''.join(f'<div><dt>{e(lb[k])}</dt><dd>{e(o[k])}</dd></div>' for k in ['transport', 'storage', 'handling', 'best'])
        opts += (f'<article class="opt" id="opt-{i + 1}"><div class="opt-media">{ph(x["photo"])}<div class="pack-icon">{PACK_ICONS[i]}</div></div>'
                 f'<div class="opt-body"><div class="pack-weight">{e(o["weight"])}</div><h2>{e(o["name"])}</h2><p class="opt-text">{e(o["text"])}</p><dl class="props">{facts}</dl></div></article>')
    head_row = ''.join(f'<th scope="col">{e(o["name"])}</th>' for o in x['options'])
    keys = ['weight', 'transport', 'storage', 'handling', 'best']
    rows = ''.join(f'<tr><th scope="row">{e(label)}</th>' + ''.join(f'<td>{e(o[k])}</td>' for o in x['options']) + '</tr>'
                   for label, k in zip(x['compareRows'], keys))
    choose = ''.join(f'<div class="adv"><span class="adv-num">0{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(x['choose']))
    body = f"""
    <section class="section section-white">
      <div class="wrap opts">{opts}</div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['compareTitle'])}</h2></div></div>
        <div class="table-wrap"><table class="cmp"><thead><tr><td></td>{head_row}</tr></thead><tbody>{rows}</tbody></table></div>
      </div>
    </section>

    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['chooseTitle'])}</h2></div><p>{e(x['chooseNote'])}</p></div>
        <div class="advantages advantages-3">{choose}</div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap"><h2>{e(x['ctaTitle'])}</h2><a class="btn btn-light" href="../#quote">{e(x['cta'])}</a></div>
    </section>"""
    return info_page(lang, 'packaging', body)


def production_page(lang):
    x = PRODUCTION[lang]
    stages = ''.join(f'<article class="stage"><div class="stage-media">{ph(x["photo"])}</div><div class="stage-body"><span class="prod-step">0{i + 1}</span><h3>{e(h)}</h3><p>{e(p_)}</p></div></article>'
                     for i, (h, p_) in enumerate(x['stages']))
    quality = ''.join(f'<div class="adv"><span class="adv-num">0{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(x['quality']))
    body = f"""
    <section class="section section-white">
      <div class="wrap">
        <div class="prod-tile prod-video video-wide"><span class="ph">{CAMERA}{e(x['video'])}</span><span class="play"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8Z"/></svg></span><h3>{e(x['videoTitle'])}</h3><p>{e(x['videoText'])}</p></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['stagesTitle'])}</h2></div></div>
        <div class="stages">{stages}</div>
      </div>
    </section>

    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['qualityTitle'])}</h2></div></div>
        <div class="advantages advantages-3">{quality}</div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap"><div><h2>{e(x['visitTitle'])}</h2><p>{e(x['visitText'])}</p></div><a class="btn btn-light" href="../{SLUG['contact'][lang]}/">{e(T[lang]['nav'][8])}</a></div>
    </section>"""
    return info_page(lang, 'production', body)


def export_page(lang):
    x, t = EXPORT[lang], T[lang]
    offer = ''.join(f'<article class="feature"><span class="adv-num">0{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i, (a, b) in enumerate(x['offer']))
    dist = ''.join(f'<li><span>{e(a)}</span><b>{e(b)}</b></li>' for a, b in x['distances'])
    steps = ''.join(f'<li><span class="step-num">{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(x['steps']))
    who = ''.join(f'<li>{e(w)}</li>' for w in x['who'])
    body = f"""
    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['offerTitle'])}</h2></div></div>
        <div class="features">{offer}</div>
      </div>
    </section>

    <section class="section export">
      <div class="wrap export-grid">
        <div><h2>{e(x['bursaTitle'])}</h2><p class="export-lead">{e(x['bursaText'])}</p><ul class="dist">{dist}</ul><p class="dist-note">{e(x['distNote'])}</p></div>
        <div class="map-card">{map_svg(t["map"])}<div class="map-legend"><span>{e(t["mapLegend"][0])}</span><span>{e(t["mapLegend"][1])}</span></div></div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['stepsTitle'])}</h2></div></div>
        <ol class="steps">{steps}</ol>
      </div>
    </section>

    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['whoTitle'])}</h2></div></div>
        <ul class="chips chips-lg">{who}</ul>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap"><h2>{e(x['ctaTitle'])}</h2><a class="btn btn-light" href="../#quote">{e(x['cta'])}</a></div>
    </section>"""
    return info_page(lang, 'export', body)


def applications_page(lang):
    x, t = APPLICATIONS[lang], T[lang]
    items = ''
    for i, (name, text) in enumerate(zip(t['apps'], x['texts'])):
        stones = [q for q in PRODUCTS if i in PRODUCT_TEXT[q[0]]['uses']]
        minis = ''.join(f'<a class="mini" href="../{FOLDER[lang]}/{q[0]}/"><img src="../../img/{q[2]}" alt="" loading="lazy" width="64" height="64"><span>{e(q[5][lang][0])}</span></a>' for q in stones)
        items += (f'<article class="opt" id="app-{i + 1}"><div class="opt-media">{ph(x["photo"])}</div>'
                  f'<div class="opt-body"><span class="adv-num">{i + 1:02d}</span><h2>{e(name)}</h2><p class="opt-text">{e(text)}</p>'
                  f'<p class="mini-title">{e(x["suited"])}</p><div class="minis">{minis}</div></div></article>')
    body = f"""
    <section class="section section-white">
      <div class="wrap opts">{items}</div>
    </section>

    <section class="cta-band">
      <div class="wrap"><h2>{e(x['ctaTitle'])}</h2><a class="btn btn-light" href="../#quote">{e(x['cta'])}</a></div>
    </section>"""
    return info_page(lang, 'applications', body)


def contact_list(lang, root):
    t = T[lang]
    return f"""<ul class="contact-list">
            <li><span class="ic">{ICON("telephone-fill", root)}</span><span><small>{e(t["cPhone"])}</small><a href="tel:{PHONE}" dir="ltr">{PHONE_SHOW}</a></span></li>
            <li><span class="ic">{ICON("whatsapp", root)}</span><span><small>{e(t["cWhatsApp"])}</small><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" dir="ltr" data-track="whatsapp">{WHATSAPP_SHOW}</a></span></li>
            <li><span class="ic">{MAIL}</span><span><small>{e(t["cEmail"])}</small><b>{e(t["cEmailVal"])}</b></span></li>
            <li><span class="ic">{PIN}</span><span><small>{e(t["cAddress"])}</small><b>{e(t["cAddressVal"])}</b></span></li>
            <li><span class="ic">{ICON("instagram", root)}</span><span><small>{e(t["cInstagram"])}</small><a href="{INSTAGRAM}" target="_blank" rel="noopener" dir="ltr">@time_global_stone</a></span></li>
          </ul>"""


def about_page(lang):
    x = ABOUT[lang]
    story = ''.join(f'<p>{e(para)}</p>' for para in x['story'])
    numbers = ''.join(f'<div><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in x['numbers'])
    values = ''.join(f'<div class="adv"><span class="adv-num">0{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(x['values']))
    more = ''.join(f'<a class="feature feature-link" href="{"../#products" if k == "products" else f"../{SLUG[k][lang]}/"}"><h3>{e(a)} <span class="arrow" aria-hidden="true">→</span></h3><p>{e(b)}</p></a>' for k, a, b in x['more'])
    body = f"""
    <section class="section section-white">
      <div class="wrap about">
        <div><h2>{e(x['storyTitle'])}</h2></div>
        <div class="about-text">{story}</div>
      </div>
    </section>

    <section class="numbers-band">
      <div class="wrap numbers">{numbers}</div>
    </section>

    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['valuesTitle'])}</h2></div></div>
        <div class="advantages">{values}</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['moreTitle'])}</h2></div></div>
        <div class="features">{more}</div>
      </div>
    </section>"""
    return info_page(lang, 'about', body)


def contact_page(lang):
    x, t = CONTACT[lang], T[lang]
    root = '../../'
    kvkk = ''.join(f'<p>{e(para)}</p>' for para in x['kvkk'])
    body = f"""
    <section class="section section-white">
      <div class="wrap contact-grid">
        <div>{contact_list(lang, root)}</div>
        <form class="card" id="contactForm">
          <h2>{e(x['formTitle'])}</h2><p>{e(x['formText'])}</p>
          <div class="fields">
            <div class="field"><label for="c-name">{e(t["fName"])} *</label><input id="c-name" name="name" required autocomplete="name"></div>
            <div class="field"><label for="c-company">{e(t["fCompany"])}</label><input id="c-company" name="company" autocomplete="organization"></div>
            <div class="field"><label for="c-phone">{e(t["fPhone"])} *</label><input id="c-phone" name="phone" type="tel" required autocomplete="tel" dir="ltr"></div>
            <div class="field"><label for="c-email">{e(t["fEmail"])}</label><input id="c-email" name="email" type="email" autocomplete="email" dir="ltr"></div>
            <div class="field full"><label for="c-country">{e(t["fCountry"])}</label><input id="c-country" name="country" autocomplete="country-name"></div>
            <div class="field full"><label for="c-message">{e(x["fMessage"])} *</label><textarea id="c-message" name="message" required></textarea></div>
            <input class="visually-hidden" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
          </div>
          <label class="consent"><input type="checkbox" required><span>{x["consent"]}</span></label>
          <div class="form-actions"><button class="btn btn-navy" type="submit">{ICON("whatsapp", root)} {e(x["send"])}</button></div>
        </form>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(x['mapTitle'])}</h2></div><p>{e(x['mapNote'])}</p></div>
        <iframe class="map-frame map-wide" title="{e(x['mapTitle'])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Bursa%2C%20T%C3%BCrkiye&z=10&output=embed"></iframe>
      </div>
    </section>

    <section class="section section-white" id="kvkk">
      <div class="wrap legal">
        <h2>{e(x['kvkkTitle'])}</h2>
        {kvkk}
        <p class="legal-todo">{e(x['legalTodo'])}</p>
      </div>
    </section>"""
    extra = {'t': {'msgHello': x['msgHello'], 'fName': t['fName'], 'fCompany': t['fCompany'], 'fPhone': t['fPhone'],
                   'fEmail': t['fEmail'], 'fCountry': t['fCountry'], 'fMessage': x['fMessage']}}
    return info_page(lang, 'contact', body, extra_data=extra)


def fmt_date(d, lang):
    y, m, day = d.split('-')
    months = {'tr': ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'],
              'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
              'ar': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']}
    return f'{int(day)} {months[lang][int(m) - 1]} {y}'


def post_card(a, lang, base):
    """Article card; base is the relative path to the blog folder."""
    x = a[lang]
    href = f'{base}{a["slug"][lang]}/'
    return (f'<article class="post"><span class="post-tag">{e(x["tag"])}</span><h3><a href="{href}">{e(x["title"])}</a></h3><p>{e(x["desc"])}</p>'
            f'<a class="product-link" href="{href}">{e(BLOG_PAGE[lang]["read"])} <span class="arrow" aria-hidden="true">→</span></a></article>')


def rich(text, lang, home):
    """Escape text and turn [label](target) into links (see v2_blog.py)."""
    by_id = {a['id']: a for a in ARTICLES}
    def href(target):
        kind, _, val = target.partition(':')
        if target == 'quote':
            return f'{home}#quote'
        if kind == 'p':
            return f'{home}{FOLDER[lang]}/{val}/'
        if kind == 'page':
            return f'{home}{SLUG[val][lang]}/'
        if kind == 'a':
            return f'{home}{BLOG_SLUG[lang]}/{by_id[val]["slug"][lang]}/'
        raise ValueError(target)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{href(m.group(2))}">{m.group(1)}</a>', e(text))


def blog_page(lang):
    cards = ''.join(post_card(a, lang, '') for a in ARTICLES)
    body = f"""
    <section class="section section-white">
      <div class="wrap"><div class="posts">{cards}</div></div>
    </section>"""
    return info_page(lang, 'blog', body)


def article_page(lang, a):
    x, bp = a[lang], BLOG_PAGE[lang]
    root, home = '../../../', '../../'
    url = f'{BASE}{lang}/{BLOG_SLUG[lang]}/{a["slug"][lang]}/'
    alt = {l: f'{BASE}{l}/{BLOG_SLUG[l]}/{a["slug"][l]}/' for l in LANGS}
    rel = {l: f'{root}{l}/{BLOG_SLUG[l]}/{a["slug"][l]}/' for l in LANGS}
    blog_name = T[lang]['nav'][SECTIONS.index('blog')]
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': x['title'], 'description': x['desc'],
          'datePublished': a['date'], 'inLanguage': lang, 'mainEntityOfPage': url,
          'author': {'@type': 'Organization', 'name': 'Time Global Stone'},
          'publisher': {'@type': 'Organization', 'name': 'Time Global Stone', 'logo': {'@type': 'ImageObject', 'url': BASE + 'assets/icon-512.png'}}}
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': PAGE[lang]['crumbs'][0], 'item': f'{BASE}{lang}/'},
        {'@type': 'ListItem', 'position': 2, 'name': blog_name, 'item': f'{BASE}{lang}/{BLOG_SLUG[lang]}/'},
        {'@type': 'ListItem', 'position': 3, 'name': x['title'], 'item': url}]}
    sections = ''.join(f'<h2>{e(h)}</h2>' + ''.join(f'<p>{rich(para, lang, home)}</p>' for para in paras) for h, paras in x['sections'])
    table = ''
    if x.get('table'):
        head_row, rows = x['table']
        table = ('<div class="table-wrap"><table class="cmp cmp-small"><thead><tr>' + ''.join(f'<th scope="col">{e(c)}</th>' for c in head_row) + '</tr></thead><tbody>'
                 + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>')
        # place the table after the second section (the worked example)
        cut = sections.find('<h2>', sections.find('<h2>', sections.find('<h2>') + 1) + 1)
        sections = sections[:cut] + table + sections[cut:] if cut > 0 else sections + table
    by_id = {q[0]: q for q in PRODUCTS}
    related = ''.join(f'<a class="mini" href="{home}{FOLDER[lang]}/{pid}/"><img src="{root}img/{by_id[pid][2]}" alt="" loading="lazy" width="64" height="64"><span>{e(by_id[pid][5][lang][0])}</span></a>' for pid in a['products'])
    others = ''.join(post_card(o, lang, '../') for o in [o for o in ARTICLES if o['id'] != a['id']][:3])
    data = {'lang': lang, 'locale': LANGS[lang][2], 'whatsapp': WHATSAPP}
    return f"""{head(lang, x['title'] + ' | Time Global Stone', x['desc'], url, alt, root, [ld, crumbs])}
{header(lang, root, home, rel, 'blog')}

  <main id="main">
    <article class="section section-white article">
      <div class="wrap article-grid">
        <div class="prose">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{e(PAGE[lang]['crumbs'][0])}</a><span aria-hidden="true">/</span><a href="../">{e(blog_name)}</a></nav>
          <p class="post-tag">{e(x['tag'])}</p>
          <h1>{e(x['title'])}</h1>
          <p class="article-date">{e(bp['updated'])}: <time datetime="{a['date']}">{fmt_date(a['date'], lang)}</time></p>
          <p class="article-intro">{e(x['intro'])}</p>
          {sections}
        </div>
        <aside class="article-aside">
          <div class="card">
            <p class="mini-title">{e(bp['related'])}</p>
            <div class="minis">{related}</div>
            <a class="btn btn-navy" href="{home}#quote">{e(bp['cta'])}</a>
          </div>
        </aside>
      </div>
    </article>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><h2>{e(bp['more'])}</h2></div><a class="btn btn-line" href="../">{e(bp['back'])}</a></div>
        <div class="posts">{others}</div>
      </div>
    </section>

    <section class="cta-band">
      <div class="wrap"><h2>{e(bp['ctaTitle'])}</h2><a class="btn btn-light" href="{home}#quote">{e(bp['cta'])}</a></div>
    </section>
  </main>

{footer(lang, home, root, data)}"""


def page(lang):
    t = T[lang]
    name, direction, locale = LANGS[lang]
    url = f'{BASE}{lang}/'
    ld = {
        '@context': 'https://schema.org', '@type': 'Organization', 'name': 'Time Global Stone',
        'url': url, 'logo': BASE + 'assets/icon-512.png', 'description': t['desc'],
        'telephone': PHONE_SHOW, 'sameAs': [INSTAGRAM],
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Bursa', 'addressCountry': 'TR'},
        'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Product', 'name': p[5]['en'][0]}} for p in PRODUCTS],
    }
    facts = ''.join(f'<div><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in t['facts'])
    about_points = ''.join(f'<li><span class="tick">✓</span>{e(p)}</li>' for p in t['aboutPoints'])
    products = ''.join(card(prod, lang, f'{FOLDER[lang]}/{prod[0]}/', '../img/') for prod in PRODUCTS)
    tiles = (f'<div class="prod-tile prod-video"><span class="ph">{CAMERA}{e(t["videoSoon"])}</span><span class="play"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8Z"/></svg></span>'
             f'<h3>{e(t["videoTitle"])}</h3><p>{e(t["videoText"])}</p></div>')
    tiles += ''.join(
        f'<div class="prod-tile"><span class="ph">{CAMERA}{e(t["photoSoon"])}</span><span class="prod-step">0{i + 1}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
        for i, (h, p) in enumerate(t['steps']))
    packs = ''.join(
        f'<article class="pack"><div class="pack-icon">{PACK_ICONS[i]}</div><div class="pack-weight">{e(w)}</div><h3>{e(h)}</h3><p>{e(p)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul></article>'
        for i, (w, h, p, pts) in enumerate(t['packs']))
    adv = ''.join(f'<div class="adv"><span class="adv-num">0{i + 1}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, p) in enumerate(t['adv']))
    exp_list = ''.join(f'<li>{CHECK}<span>{e(x)}</span></li>' for x in t['expList'])
    apps = ''.join(f'<div class="app"><span>{i + 1:02d}</span>{e(a)}</div>' for i, a in enumerate(t['apps']))
    stone_opts = ''.join(f'<option value="{p[0]}">{e(p[5][lang][0])}</option>' for p in PRODUCTS)
    pack_opts = ''.join(f'<option value="{i}">{e(o)}</option>' for i, o in enumerate(t['packOptions']))
    posts = ''.join(post_card(a, lang, f'{BLOG_SLUG[lang]}/') for a in ARTICLES[:3])
    data = {
        'lang': lang, 'locale': locale, 'whatsapp': WHATSAPP, 'sizes': SIZES,
        'products': [{'id': p[0], 'name': p[5][lang][0], 'sizes': p[4], 'density': p[3]} for p in PRODUCTS],
        't': {k: t[k] for k in ['calcTonnes', 'calcKg', 'needQty', 'msgHello', 'fName', 'fCompany', 'fPhone', 'fEmail', 'fCountry', 'fDelivery', 'fNotes']},
    }
    return f'''{head(lang, t["title"], t["desc"], url, {l: f'{BASE}{l}/' for l in LANGS}, '../', [ld], '../img/hero.jpg')}
{header(lang, '../', '', {l: f'../{l}/' for l in LANGS})}

  <main id="main">
    <section class="hero" aria-labelledby="h1">
      <div class="hero-copy">
        <p class="kicker">{e(t["kicker"])}</p>
        <h1 id="h1">{e(t["h1"])}</h1>
        <p class="hero-lead">{e(t["lead"])}</p>
        <div class="hero-ctas"><a class="btn btn-navy" href="#products">{e(t["ctaProducts"])}</a><a class="btn btn-line" href="#quote">{e(t["ctaQuote"])}</a></div>
        <div class="hero-facts">{facts}</div>
      </div>
      <div class="hero-media">
        <img src="../img/hero.jpg" alt="{e(PRODUCTS[0][5][lang][0])}" width="896" height="1195" fetchpriority="high">
        <div class="hero-badge"><span class="pin">{PIN}</span><span><strong>{e(t["badgeTitle"])}</strong>{e(t["badgeText"])}</span></div>
      </div>
    </section>

    <section class="section section-white" id="about">
      <div class="wrap about">
        <div><p class="eyebrow">{e(t["aboutEyebrow"])}</p><h2>{e(t["aboutTitle"])}</h2></div>
        <div class="about-text"><p>{e(t["about"][0])}</p><p>{e(t["about"][1])}</p><ul class="about-points">{about_points}</ul></div>
      </div>
    </section>

    <section class="section" id="products">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(t["prodEyebrow"])}</p><h2>{e(t["prodTitle"])}</h2></div><p>{e(t["prodText"])}</p></div>
        <div class="products">{products}</div>
      </div>
    </section>

    <section class="section section-white" id="production">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(t["plantEyebrow"])}</p><h2>{e(t["plantTitle"])}</h2></div><p>{e(t["plantText"])}</p></div>
        <div class="production">{tiles}</div>
        <div class="products-cta"><a class="btn btn-line" href="{SLUG['production'][lang]}/">{e(t["nav"][3])} <span class="arrow" aria-hidden="true">→</span></a></div>
      </div>
    </section>

    <section class="section section-sand" id="packaging">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(t["packEyebrow"])}</p><h2>{e(t["packTitle"])}</h2></div><p>{e(t["packText"])}</p></div>
        <div class="packs">{packs}</div>
        <div class="products-cta"><a class="btn btn-line" href="{SLUG['packaging'][lang]}/">{e(t["nav"][4])} <span class="arrow" aria-hidden="true">→</span></a></div>
      </div>
    </section>

    <section class="section section-white">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(t["advEyebrow"])}</p><h2>{e(t["advTitle"])}</h2></div></div>
        <div class="advantages">{adv}</div>
      </div>
    </section>

    <section class="section export" id="export">
      <div class="wrap export-grid">
        <div><p class="eyebrow">{e(t["expEyebrow"])}</p><h2>{e(t["expTitle"])}</h2><p class="export-lead">{e(t["expText"])}</p><ul class="export-list">{exp_list}</ul><a class="btn btn-light" style="margin-top:28px" href="{SLUG['export'][lang]}/">{e(t["nav"][6])} <span class="arrow" aria-hidden="true">→</span></a></div>
        <div class="map-card">{map_svg(t["map"])}<div class="map-legend"><span>{e(t["mapLegend"][0])}</span><span>{e(t["mapLegend"][1])}</span></div></div>
      </div>
    </section>

    <section class="section" id="applications">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(t["appEyebrow"])}</p><h2>{e(t["appTitle"])}</h2></div></div>
        <div class="apps">{apps}</div>
        <div class="products-cta"><a class="btn btn-line" href="{SLUG['applications'][lang]}/">{e(t["nav"][5])} <span class="arrow" aria-hidden="true">→</span></a></div>
      </div>
    </section>

    <section class="section section-white" id="quote">
      <div class="wrap quote-grid">
        <form class="card calc" id="calcForm" novalidate>
          <h2>{e(t["calcTitle"])}</h2><p>{e(t["calcText"])}</p>
          <div class="fields">
            <div class="field"><label for="area">{e(t["cArea"])}</label><input id="area" name="area" type="number" min="0" step="any" inputmode="decimal" placeholder="50"></div>
            <div class="field"><label for="depth">{e(t["cDepth"])}</label><input id="depth" name="depth" type="number" min="0" step="any" inputmode="decimal" placeholder="5"></div>
            <div class="field full"><label for="stone">{e(t["cStone"])}</label><select id="stone" name="stone">{stone_opts}</select></div>
          </div>
          <div class="calc-result" id="calcResult" hidden aria-live="polite"><strong></strong><span></span></div>
          <p class="calc-note">{e(t["calcNote"])}</p>
          <button class="btn btn-navy" type="submit">{e(t["calcBtn"])}</button>
        </form>

        <form class="card" id="quoteForm">
          <p class="eyebrow">{e(t["qEyebrow"])}</p><h2>{e(t["qTitle"])}</h2><p>{e(t["qText"])}</p>
          <div class="lines" id="lines"></div>
          <button class="add-line" type="button" id="addLine">{e(t["addLine"])}</button>
          <p class="form-section-title">{e(t["you"])}</p>
          <div class="fields">
            <div class="field"><label for="f-name">{e(t["fName"])} *</label><input id="f-name" name="name" required autocomplete="name"></div>
            <div class="field"><label for="f-company">{e(t["fCompany"])}</label><input id="f-company" name="company" autocomplete="organization"></div>
            <div class="field"><label for="f-phone">{e(t["fPhone"])} *</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" dir="ltr"></div>
            <div class="field"><label for="f-email">{e(t["fEmail"])}</label><input id="f-email" name="email" type="email" autocomplete="email" dir="ltr"></div>
            <div class="field"><label for="f-country">{e(t["fCountry"])} *</label><input id="f-country" name="country" required autocomplete="country-name"></div>
            <div class="field"><label for="f-delivery">{e(t["fDelivery"])}</label><input id="f-delivery" name="delivery"></div>
            <div class="field full"><label for="f-notes">{e(t["fNotes"])}</label><textarea id="f-notes" name="notes"></textarea></div>
            <input class="visually-hidden" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
          </div>
          <label class="consent"><input type="checkbox" required><span>{t["consent"].replace('href="#kvkk"', f'href="{SLUG["contact"][lang]}/#kvkk"')}</span></label>
          <p class="form-error" id="formError" hidden role="alert"></p>
          <div class="form-actions"><button class="btn btn-navy" type="submit">{ICON("whatsapp")} {e(t["send"])}</button><span class="form-note">{e(t["formNote"])}</span></div>
        </form>
        <template id="lineTpl"><div class="line">
          <div class="field"><label class="line-label" data-for="product">{e(t["lProduct"])}</label><select name="product">{stone_opts}</select></div>
          <div class="field"><label class="line-label" data-for="size">{e(t["lSize"])}</label><select name="size" dir="ltr"></select></div>
          <div class="field"><label class="line-label" data-for="packing">{e(t["lPacking"])}</label><select name="packing">{pack_opts}</select></div>
          <div class="field"><label class="line-label" data-for="tonnes">{e(t["lTonnes"])}</label><input name="tonnes" type="number" min="0" step="any" inputmode="decimal"></div>
          <button class="line-remove" type="button" aria-label="{e(t["remove"])}" title="{e(t["remove"])}">×</button>
        </div></template>
      </div>
    </section>

    <section class="section section-sand" id="blog">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">{e(t["blogEyebrow"])}</p><h2>{e(t["blogTitle"])}</h2></div></div>
        <div class="posts">{posts}</div>
        <div class="products-cta"><a class="btn btn-line" href="{BLOG_SLUG[lang]}/">{e(BLOG_PAGE[lang]["back"])} <span class="arrow" aria-hidden="true">→</span></a></div>
      </div>
    </section>

    <section class="section" id="contact">
      <div class="wrap contact-grid">
        <div>
          <p class="eyebrow">{e(t["cEyebrow"])}</p><h2>{e(t["cTitle"])}</h2><p style="margin-top:12px">{e(t["cText"])}</p>
          <ul class="contact-list">
            <li><span class="ic">{ICON("telephone-fill")}</span><span><small>{e(t["cPhone"])}</small><a href="tel:{PHONE}" dir="ltr">{PHONE_SHOW}</a></span></li>
            <li><span class="ic">{ICON("whatsapp")}</span><span><small>{e(t["cWhatsApp"])}</small><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" dir="ltr">{WHATSAPP_SHOW}</a></span></li>
            <li><span class="ic">{MAIL}</span><span><small>{e(t["cEmail"])}</small><b>{e(t["cEmailVal"])}</b></span></li>
            <li><span class="ic">{PIN}</span><span><small>{e(t["cAddress"])}</small><b>{e(t["cAddressVal"])}</b></span></li>
            <li><span class="ic">{ICON("instagram")}</span><span><small>{e(t["cInstagram"])}</small><a href="{INSTAGRAM}" target="_blank" rel="noopener" dir="ltr">@time_global_stone</a></span></li>
          </ul>
        </div>
        <iframe class="map-frame" title="Bursa" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Bursa%2C%20T%C3%BCrkiye&z=10&output=embed"></iframe>
      </div>
    </section>
  </main>

{footer(lang, '', '../', data)}'''


LOCAL_LINK = re.compile(r'(href|src)="([^"]*)"')


def file_friendly(html):
    """Point relative folder links at their index.html, so the site also works opened from disk (file://).
    Web addresses (canonical, hreflang, sitemap) stay clean; only relative links change."""
    def fix(m):
        attr, url = m.groups()
        if not url or url.startswith(('http:', 'https:', 'mailto:', 'tel:', '#', 'data:', '/')):
            return m.group(0)
        cut = min([i for i in (url.find('?'), url.find('#')) if i >= 0], default=len(url))
        path, rest = url[:cut], url[cut:]
        if path.endswith('/') or path in ('', '.', '..'):
            if path in ('.', '..'):
                path += '/'
            if path == '' and not rest.startswith('?'):
                return m.group(0)
            path += 'index.html'
        return f'{attr}="{path}{rest}"'
    return LOCAL_LINK.sub(fix, html)


def main():
    for lang in LANGS:
        d = OUT / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(page(lang), encoding='utf-8', newline='\n')
        for key, build in (('packaging', packaging_page), ('production', production_page), ('export', export_page), ('applications', applications_page), ('about', about_page), ('contact', contact_page), ('blog', blog_page)):
            pg = d / SLUG[key][lang]
            pg.mkdir(parents=True, exist_ok=True)
            (pg / 'index.html').write_text(build(lang), encoding='utf-8', newline='\n')
        for art in ARTICLES:
            ad = d / BLOG_SLUG[lang] / art['slug'][lang]
            ad.mkdir(parents=True, exist_ok=True)
            (ad / 'index.html').write_text(article_page(lang, art), encoding='utf-8', newline='\n')
        for prod in PRODUCTS:
            pd = d / FOLDER[lang] / prod[0]
            pd.mkdir(parents=True, exist_ok=True)
            (pd / 'index.html').write_text(product_page(lang, prod), encoding='utf-8', newline='\n')
    urls = [f'{BASE}{l}/' for l in LANGS] + [f'{BASE}{l}/{SLUG[k][l]}/' for k in SLUG for l in LANGS] + [f'{BASE}{l}/{BLOG_SLUG[l]}/{art["slug"][l]}/' for art in ARTICLES for l in LANGS] + [f'{BASE}{l}/{FOLDER[l]}/{prod[0]}/' for l in LANGS for prod in PRODUCTS]
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8', newline='\n')
    alts = ''.join(f'\n<link rel="alternate" hreflang="{l}" href="{BASE}{l}/">' for l in LANGS)
    # The main address picks a language: ?lang= from old links first, then the browser language.
    (OUT / 'index.html').write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Time Global Stone — Natural Pebble Manufacturer in Bursa, Turkey</title>
<meta name="description" content="Time Global Stone produces round, polished natural pebbles at its own plant in Bursa, Turkey. Türkçe · English · العربية">
<link rel="canonical" href="{BASE}en/">{alts}
<link rel="alternate" hreflang="x-default" href="{BASE}en/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<script>(function(){{var q=new URLSearchParams(location.search).get('lang');var l=(q||navigator.language||'en').slice(0,2).toLowerCase();location.replace((l==='tr'||l==='ar'?l:'en')+'/index.html');}})();</script>
</head><body style="font-family:system-ui,sans-serif;text-align:center;padding:60px 20px">
<p><a href="tr/">Türkçe</a> · <a href="en/">English</a> · <a href="ar/" lang="ar">العربية</a></p></body></html>
""", encoding='utf-8', newline='\n')
    (OUT / '404.html').write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Page not found — Time Global Stone</title><link rel="icon" href="{BASE}assets/favicon.svg" type="image/svg+xml"></head>
<body style="font-family:system-ui,sans-serif;text-align:center;padding:80px 20px;color:#18202e;background:#f7f5f1">
<h1 style="font-size:28px">Page not found · Sayfa bulunamadı · <span lang="ar">الصفحة غير موجودة</span></h1>
<p><a href="{BASE}tr/">Türkçe</a> · <a href="{BASE}en/">English</a> · <a href="{BASE}ar/" lang="ar">العربية</a></p>
</body></html>
""", encoding='utf-8', newline='\n')
    (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n', encoding='utf-8', newline='\n')
    for f in [OUT / 'index.html'] + [q for lang in LANGS for q in (OUT / lang).rglob('index.html')]:
        f.write_text(file_friendly(f.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
    print('built', ', '.join(LANGS), f'with {len(PRODUCTS)} product pages each')
    make_deploy()


HTACCESS = '''# Time Global Stone on Hostinger
DirectoryIndex index.html
ErrorDocument 404 /404.html
Options -Indexes

RewriteEngine On
# Always use https and the address without www
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteCond %{HTTP_HOST} ^(?:www\\.)?(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/jpeg "access plus 1 month"
  ExpiresByType image/png "access plus 1 month"
  ExpiresByType image/svg+xml "access plus 1 month"
  ExpiresByType text/css "access plus 1 week"
  ExpiresByType application/javascript "access plus 1 week"
  ExpiresByType text/javascript "access plus 1 week"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css text/javascript application/javascript image/svg+xml application/xml text/xml
</IfModule>
'''

# Everything the website needs on the server; nothing else (no scripts, price lists or notes).
DEPLOY_FILES = ['index.html', '404.html', 'robots.txt', 'sitemap.xml', 'google01e9e9b315a193cb.html',
                'assets/site.css', 'assets/site.js', 'assets/favicon.svg', 'assets/favicon-32.png',
                'assets/apple-touch-icon.png', 'assets/icon-192.png', 'assets/icon-512.png',
                'assets/icons/LICENSE-bootstrap-icons']
DEPLOY_DIRS = list(LANGS) + ['img']


def make_deploy():
    """Fresh deploy/ folder and deploy.zip: upload the contents to Hostinger's public_html."""
    if DEPLOY.exists():
        shutil.rmtree(DEPLOY)
    for f in DEPLOY_FILES:
        (DEPLOY / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(OUT / f, DEPLOY / f)
    for d in DEPLOY_DIRS:
        shutil.copytree(OUT / d, DEPLOY / d)
    (DEPLOY / '.htaccess').write_text(HTACCESS, encoding='utf-8', newline='\n')
    files = sorted(q for q in DEPLOY.rglob('*') if q.is_file())
    with zipfile.ZipFile(ROOT / 'deploy.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for q in files:
            z.write(q, q.relative_to(DEPLOY).as_posix())
    print(f'deploy/: {len(files)} files, deploy.zip ready')


if __name__ == '__main__':
    main()
