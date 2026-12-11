"""Blog articles for the v2 site. Add or edit an article here, then run python scripts/build_v2.py.

Each article: id, date (YYYY-MM-DD), slug per language, and per language: tag, title, desc, intro,
sections [(heading, [paragraphs])], optional table (header row + rows).
Links inside text: [text](target) where target is
  p:<product id>      a product page          page:<key>   packaging/production/export/applications/about/contact
  quote               the homepage quote form and calculator        a:<article id>  another article
"""

BLOG_SLUG = {'tr': 'blog', 'en': 'blog', 'ar': 'blog'}

BLOG_PAGE = {
    'tr': dict(title='Blog: Doğal Taş ve Peyzaj Rehberleri | Time Global Stone',
               desc='Dekoratif taş miktarı hesaplama, bahçe için doğru taşı seçme, Gabion taşları ve boyut seçimi hakkında pratik rehberler.',
               kicker='Blog', h1='Doğal taş ve peyzaj rehberleri',
               lead='Projenizi planlarken işinize yarayacak pratik bilgiler: ne kadar taş gerekir, hangi taş ve hangi boyut seçilmeli.',
               read='Yazıyı okuyun', back='Tüm yazılar', related='İlgili ürünler', more='Diğer yazılar',
               ctaTitle='Projeniz için doğru taşı ve miktarı birlikte belirleyelim.', cta='Teklif isteyin', updated='Yayın tarihi'),
    'en': dict(title='Blog: Natural Stone and Landscaping Guides | Time Global Stone',
               desc='Practical guides on how much decorative stone you need, choosing stones for gardens, gabion stones and picking the right pebble size.',
               kicker='Blog', h1='Natural stone and landscaping guides',
               lead='Practical knowledge for planning your project: how much stone you need, which stone and which size to choose.',
               read='Read the article', back='All articles', related='Related products', more='More articles',
               ctaTitle='Let us choose the right stone and quantity for your project together.', cta='Request a quote', updated='Published'),
    'ar': dict(title='المدونة: أدلة الأحجار الطبيعية وتنسيق الحدائق | تايم غلوبال ستون',
               desc='أدلة عملية حول كمية أحجار الزينة المطلوبة، واختيار الأحجار المناسبة للحدائق، وأحجار Gabion، واختيار المقاس المناسب.',
               kicker='المدونة', h1='أدلة الأحجار الطبيعية وتنسيق الحدائق',
               lead='معلومات عملية تساعدك في تخطيط مشروعك: كم تحتاج من الأحجار، وأي حجر وأي مقاس تختار.',
               read='اقرأ المقال', back='جميع المقالات', related='منتجات ذات صلة', more='مقالات أخرى',
               ctaTitle='لنختر معاً الحجر والكمية المناسبين لمشروعك.', cta='اطلب عرض سعر', updated='تاريخ النشر'),
}

ARTICLES = [
    dict(
        id='stone-per-m2', date='2026-12-11', products=['white-crystal', 'river-pebble', 'ponza'],
        slug={'tr': 'metrekareye-kac-kg-tas-gerekir', 'en': 'how-much-decorative-stone-per-square-metre', 'ar': 'how-much-decorative-stone-per-square-metre'},
        tr=dict(
            tag='Rehber', title='Metrekareye kaç kg dekoratif taş gerekir?',
            desc='Dekoratif çakıl taşı miktarını alan, katman kalınlığı ve taş yoğunluğuyla hesaplayın. Örnek tablolar ve pratik ipuçları.',
            intro='Dekoratif taş siparişi verirken en sık sorulan soru, ne kadar taş gerektiğidir. Cevap üç şeye bağlıdır: alan, katman kalınlığı ve taşın yoğunluğu.',
            sections=[
                ('Basit formül', ['Gereken miktar (ton) = alan (m²) × katman kalınlığı (m) × yığın yoğunluğu (ton/m³).',
                                  'Çakıl taşlarının yığın yoğunluğu genellikle 1,5–1,7 ton/m³ arasındadır. Pomza (Ponza) taşı çok daha hafiftir; yaklaşık 0,6–0,7 ton/m³.']),
                ('Örnek hesap', ['50 m² bir alanı 5 cm kalınlığında örtmek istiyorsanız: 50 × 0,05 × 1,6 = 4 ton taş gerekir. Bu, metrekare başına yaklaşık 80 kg demektir.']),
                ('Hangi kalınlık?', ['Dekoratif zemin örtüsü için 3–5 cm genellikle yeterlidir. Yürüyüş yollarında 5–8 cm daha iyi sonuç verir. Pratik bir kural: katman, taşın boyutunun en az iki katı kalınlığında olmalıdır.',
                                     'Hesabınızı hızlıca yapmak için [miktar hesaplayıcımızı](quote) kullanabilir, sonucu tek tıkla teklif talebine ekleyebilirsiniz.']),
                ('Pratik ipuçları', ['Zemini önce düzleyin ve altına jeotekstil serin; taş toprağa karışmaz ve daha az taş gerekir.',
                                     'Kenarlarda ve düzensiz alanlarda kayıplar için yaklaşık %5–10 fazla sipariş verin.',
                                     'Hesap tahminidir; gerçek miktar taşın türüne, boyutuna ve serilme şekline göre değişir.']),
            ],
            table=(['Katman kalınlığı', 'Çakıl taşı (1,6 t/m³)', 'Ponza (0,65 t/m³)'],
                   [['3 cm', '~48 kg/m²', '~20 kg/m²'], ['5 cm', '~80 kg/m²', '~33 kg/m²'], ['8 cm', '~128 kg/m²', '~52 kg/m²']]),
        ),
        en=dict(
            tag='Guide', title='How many kilograms of decorative stone per square metre?',
            desc='Work out how much decorative pebble you need from area, layer depth and stone density. Worked examples, a quick table and practical tips.',
            intro='The most common question when ordering decorative stone is how much you need. The answer depends on three things: the area, the depth of the layer and the density of the stone.',
            sections=[
                ('The simple formula', ['Quantity (tonnes) = area (m²) × layer depth (m) × bulk density (t/m³).',
                                        'Pebbles usually have a bulk density of 1.5–1.7 t/m³. Pumice (Ponza) is much lighter, around 0.6–0.7 t/m³.']),
                ('A worked example', ['To cover 50 m² at a depth of 5 cm: 50 × 0.05 × 1.6 = 4 tonnes of stone. That is about 80 kg per square metre.']),
                ('Which depth?', ['For a decorative ground cover, 3–5 cm is usually enough. Walkways do better at 5–8 cm. A practical rule: the layer should be at least twice as deep as the stone size.',
                                  'To do the sum quickly, use our [quantity calculator](quote): it can add the result to a quote request in one click.']),
                ('Practical tips', ['Level the ground first and lay a geotextile underneath: the stone will not sink into the soil and you will need less of it.',
                                    'Order about 5–10% extra to cover edges and irregular areas.',
                                    'This is an estimate: the real amount depends on the stone, its size and how it is laid.']),
            ],
            table=(['Layer depth', 'Pebbles (1.6 t/m³)', 'Ponza (0.65 t/m³)'],
                   [['3 cm', '~48 kg/m²', '~20 kg/m²'], ['5 cm', '~80 kg/m²', '~33 kg/m²'], ['8 cm', '~128 kg/m²', '~52 kg/m²']]),
        ),
        ar=dict(
            tag='دليل', title='كم كيلوغراماً من أحجار الزينة نحتاج لكل متر مربع؟',
            desc='احسب كمية حصى الزينة التي تحتاجها من المساحة وسماكة الطبقة وكثافة الحجر، مع أمثلة وجدول سريع ونصائح عملية.',
            intro='السؤال الأكثر شيوعاً عند طلب أحجار الزينة هو: كم نحتاج؟ والإجابة تعتمد على ثلاثة أمور: المساحة، وسماكة الطبقة، وكثافة الحجر.',
            sections=[
                ('المعادلة البسيطة', ['الكمية (طن) = المساحة (م²) × سماكة الطبقة (م) × الكثافة الحجمية (طن/م³).',
                                      'تتراوح الكثافة الحجمية للحصى عادة بين 1.5 و1.7 طن/م³. أما حجر الخفاف (بونزا) فهو أخف بكثير، نحو 0.6–0.7 طن/م³.']),
                ('مثال عملي', ['لتغطية مساحة 50 م² بسماكة 5 سم: 50 × 0.05 × 1.6 = 4 أطنان من الأحجار، أي نحو 80 كغ لكل متر مربع.']),
                ('ما السماكة المناسبة؟', ['لتغطية زخرفية للأرض تكفي عادة سماكة 3–5 سم، أما ممرات المشاة فالأفضل 5–8 سم. قاعدة عملية: يجب أن تكون سماكة الطبقة ضعف مقاس الحجر على الأقل.',
                                          'لإجراء الحساب بسرعة، استخدم [حاسبة الكمية](quote) لدينا، ويمكنك إضافة النتيجة إلى طلب عرض السعر بنقرة واحدة.']),
                ('نصائح عملية', ['سوِّ الأرض أولاً وافرش تحتها قماشاً أرضياً (جيوتكستايل)، فلا تغوص الأحجار في التربة وتحتاج كمية أقل.',
                                 'اطلب كمية إضافية بنحو 5–10% لتغطية الحواف والمساحات غير المنتظمة.',
                                 'الحساب تقديري، وتختلف الكمية الفعلية حسب نوع الحجر ومقاسه وطريقة فرده.']),
            ],
            table=(['سماكة الطبقة', 'حصى (1.6 طن/م³)', 'بونزا (0.65 طن/م³)'],
                   [['3 سم', 'حوالي 48 كغ/م²', 'حوالي 20 كغ/م²'], ['5 سم', 'حوالي 80 كغ/م²', 'حوالي 33 كغ/م²'], ['8 سم', 'حوالي 128 كغ/م²', 'حوالي 52 كغ/م²']]),
        ),
    ),
    dict(
        id='best-garden-stones', date='2026-12-11', products=['white-crystal', 'black-storm', 'river-pebble', 'rainbow'],
        slug={'tr': 'bahce-icin-en-iyi-dogal-taslar', 'en': 'best-natural-stones-for-gardens', 'ar': 'best-natural-stones-for-gardens'},
        tr=dict(
            tag='Seçim', title='Bahçe için en iyi doğal taşlar hangileri?',
            desc='Modern, doğal veya renkli bir bahçe için hangi dekoratif taş seçilmeli? Bahçe tarzına göre doğal çakıl taşı seçim rehberi.',
            intro='“En iyi” taş, bahçenizden ne beklediğinize bağlıdır. Aşağıda bahçe tarzına göre hangi taşların öne çıktığını bulabilirsiniz.',
            sections=[
                ('Modern ve kontrastlı bahçeler', ['Beyaz ve siyah taşlar keskin çizgiler ve güçlü kontrast oluşturur. [White Kristal](p:white-crystal) yeşil bitkileri öne çıkarır; [Black Storm](p:black-storm) ve [Bazalt](p:basalt) koyu, modern bir zemin sağlar.']),
                ('Doğal görünüm', ['Bahçenin çevreyle bütünleşmesini istiyorsanız yumuşak tonlu taşlar seçin. [River Pebble](p:river-pebble), [Granite](p:granite) ve [Mix](p:mix) doğal ve sakin bir görünüm verir.']),
                ('Renk ve karakter', ['Renk katmak için [Rainbow](p:rainbow), [Pink](p:pink), [Maroon](p:maroon) veya [Green Angel](p:green-angel) kullanın. Bu taşlar küçük alanlarda, saksılarda veya beyaz taşla birlikte şeritler halinde çok iyi görünür.']),
                ('Bitkiler ve saksılar', ['Saksı üstünde ve bitki yataklarında hafif ve gözenekli [Ponza](p:ponza) nemi korur ve toprağın havalanmasına yardım eder.']),
                ('Seçmeden önce', ['Rengi gün ışığında görün: aynı taş ıslakken ve kuruyken farklı görünür. Büyük projelerde numune isteyin ve boyutu da birlikte seçin; bunun için [doğru boyut rehberimize](a:choosing-size) bakabilirsiniz.']),
            ],
        ),
        en=dict(
            tag='Choosing', title='Which natural stones are best for gardens?',
            desc='Which decorative stone suits a modern, natural or colourful garden? A guide to choosing natural pebbles by garden style.',
            intro='The “best” stone depends on what you want from your garden. Below you will find which stones stand out for each garden style.',
            sections=[
                ('Modern, high-contrast gardens', ['White and black stones create clean lines and strong contrast. [White Crystal](p:white-crystal) makes green planting stand out; [Black Storm](p:black-storm) and [Basalt](p:basalt) give a dark, modern ground.']),
                ('A natural look', ['If you want the garden to blend with its surroundings, choose soft-toned stones. [River Pebble](p:river-pebble), [Granite](p:granite) and [Mix](p:mix) give a calm, natural look.']),
                ('Colour and character', ['To add colour, use [Rainbow](p:rainbow), [Pink](p:pink), [Maroon](p:maroon) or [Green Angel](p:green-angel). They look best in small areas, in planters, or as bands alongside white stone.']),
                ('Plants and pots', ['On top of pots and in planting beds, light and porous [Ponza](p:ponza) keeps moisture in and helps the soil breathe.']),
                ('Before you choose', ['See the colour in daylight: the same stone looks different wet and dry. For large projects, ask for a sample and choose the size at the same time; our [size guide](a:choosing-size) helps.']),
            ],
        ),
        ar=dict(
            tag='اختيار', title='ما أفضل أنواع الأحجار الطبيعية لتزيين الحدائق؟',
            desc='أي أحجار الزينة تناسب الحديقة العصرية أو الطبيعية أو الملوّنة؟ دليل لاختيار الحصى الطبيعي حسب طراز الحديقة.',
            intro='يعتمد “أفضل” حجر على ما تريده من حديقتك. ستجد أدناه الأحجار الأبرز لكل طراز من الحدائق.',
            sections=[
                ('حدائق عصرية بتباين قوي', ['تمنح الأحجار البيضاء والسوداء خطوطاً واضحة وتبايناً قوياً. يُبرز [وايت كريستال](p:white-crystal) النباتات الخضراء، بينما يمنح [بلاك ستورم](p:black-storm) و[البازلت](p:basalt) أرضية داكنة وعصرية.']),
                ('مظهر طبيعي', ['إذا أردت أن تنسجم الحديقة مع محيطها، فاختر أحجاراً بدرجات هادئة. يمنح [ريفر بيبل](p:river-pebble) و[غرانيت](p:granite) و[ميكس](p:mix) مظهراً طبيعياً هادئاً.']),
                ('لون وطابع مميز', ['لإضافة الألوان استخدم [رينبو](p:rainbow) أو [بينك](p:pink) أو [مارون](p:maroon) أو [جرين أنجل](p:green-angel). تبدو أجمل في المساحات الصغيرة أو الأصص أو كشرائط بجانب الحجر الأبيض.']),
                ('النباتات والأصص', ['فوق تربة الأصص وفي أحواض الزراعة، يحافظ حجر [بونزا](p:ponza) الخفيف والمسامي على الرطوبة ويساعد على تهوية التربة.']),
                ('قبل أن تختار', ['شاهد اللون في ضوء النهار، فالحجر نفسه يبدو مختلفاً وهو مبلل أو جاف. في المشاريع الكبيرة اطلب عيّنة واختر المقاس في الوقت نفسه، ويساعدك في ذلك [دليل اختيار المقاس](a:choosing-size).']),
            ],
        ),
    ),
    dict(
        id='what-are-tumbled-stones', date='2026-12-11', products=['white-crystal', 'granite', 'black-storm'],
        slug={'tr': 'yuvarlak-dogal-tas-nedir-nasil-uretilir', 'en': 'what-are-tumbled-natural-pebbles', 'ar': 'what-are-tumbled-natural-pebbles'},
        tr=dict(
            tag='Bilgi', title='Yuvarlak doğal taşlar nedir ve nasıl üretilir?',
            desc='Yuvarlak, parlatılmış doğal çakıl taşları nedir, nasıl üretilir ve neden peyzajda bu kadar çok kullanılır?',
            intro='Yuvarlak doğal taşlar, kenarları yumuşatılmış ve yüzeyi parlatılmış doğal taş parçalarıdır. Peyzajda hem görünümleri hem de kullanım rahatlıkları nedeniyle tercih edilirler.',
            sections=[
                ('Nasıl üretilir?', ['Doğal taş parçaları tamburlarda döndürülür. Taşlar birbirine sürtündükçe keskin kenarları aşınır ve yüzeyleri parlar. Ardından elekten geçirilerek boyutlarına göre ayrılır ve paketlenir.',
                                     'Bu süreç [Bursa’daki tesisimizde](page:production) baştan sona yapılır.']),
                ('Neden yuvarlak?', ['Yuvarlak taşların keskin kenarı yoktur; üzerinde yürümek daha rahattır ve çocuklu, evcil hayvanlı alanlarda daha güvenlidir. Işığı yumuşak yansıtır ve daha zarif görünür.']),
                ('Doğal renk', ['Taşın rengi boyanmaz veya kaplanmaz; gördüğünüz renk taşın kendisidir. Bu nedenle renk zamanla soymaz, sadece doğal olarak eskir.']),
                ('Nerelerde kullanılır?', ['Bahçe peyzajı, yürüyüş yolları, saksılar, havuz çevresi ve Gabion uygulamaları en yaygın kullanım alanlarıdır. Ayrıntılar için [kullanım alanları](page:applications) sayfamıza bakın.']),
            ],
        ),
        en=dict(
            tag='Explainer', title='What are tumbled natural pebbles and how are they made?',
            desc='What are round, polished natural pebbles, how are they produced and why are they used so widely in landscaping?',
            intro='Tumbled natural pebbles are pieces of natural stone with softened edges and a polished surface. Landscapers choose them for their look and because they are comfortable to use.',
            sections=[
                ('How are they made?', ['Pieces of natural stone turn in tumblers. As the stones rub against each other, their sharp edges wear away and their surfaces take on a polish. They are then screened into sizes and packed.',
                                        'At Time Global Stone this happens from start to finish at [our plant in Bursa](page:production).']),
                ('Why round?', ['Rounded stones have no sharp edges, so they are more comfortable underfoot and safer around children and pets. They reflect light softly and look more refined.']),
                ('Natural colour', ['The stone is never painted or coated: the colour you see is the stone itself. That means the colour does not peel off; it only ages naturally.']),
                ('Where are they used?', ['Garden landscaping, walkways, planters, pool surrounds and gabions are the most common uses. See our [applications](page:applications) page for more.']),
            ],
        ),
        ar=dict(
            tag='تعريف', title='ما هي الأحجار الطبيعية المستديرة وكيف يتم إنتاجها؟',
            desc='ما هي الأحجار الطبيعية المستديرة والمصقولة، وكيف تُنتج، ولماذا تُستخدم على نطاق واسع في تنسيق الحدائق؟',
            intro='الأحجار الطبيعية المستديرة هي قطع من الحجر الطبيعي ذات حواف ناعمة وسطح مصقول. يختارها مصممو الحدائق لمظهرها ولسهولة استخدامها.',
            sections=[
                ('كيف تُنتج؟', ['تدور قطع الحجر الطبيعي داخل آلات التدوير، ومع احتكاك الأحجار ببعضها تتآكل حوافها الحادة ويصبح سطحها مصقولاً. ثم تُغربل حسب المقاسات وتُعبأ.',
                                'تتم هذه العملية كاملة في [منشأتنا في بورصة](page:production).']),
                ('لماذا مستديرة؟', ['لا حواف حادة للأحجار المستديرة، لذا فهي أكثر راحة عند المشي عليها وأكثر أماناً حول الأطفال والحيوانات الأليفة، كما تعكس الضوء بنعومة وتبدو أكثر أناقة.']),
                ('لون طبيعي', ['لا يُطلى الحجر ولا يُغلَّف، فاللون الذي تراه هو لون الحجر نفسه، ولذلك لا يتقشر اللون مع الوقت بل يتقادم بشكل طبيعي.']),
                ('أين تُستخدم؟', ['أكثر استخداماتها شيوعاً: تنسيق الحدائق وممرات المشاة والأصص ومحيط المسابح وسلال Gabion. لمزيد من التفاصيل راجع صفحة [مجالات الاستخدام](page:applications).']),
            ],
        ),
    ),
    dict(
        id='landscaping-uses', date='2026-12-11', products=['river-pebble', 'white-crystal', 'basalt'],
        slug={'tr': 'peyzaj-taslarinin-kullanim-alanlari', 'en': 'where-landscaping-stones-are-used', 'ar': 'where-landscaping-stones-are-used'},
        tr=dict(
            tag='Uygulama', title='Peyzaj taşlarının kullanım alanları nelerdir?',
            desc='Dekoratif doğal taşlar bahçeden otele, yürüyüş yolundan havuz çevresine nerelerde kullanılır? Uygulama alanları ve öneriler.',
            intro='Doğal çakıl taşları, düşük bakım ihtiyacı ve kalıcı görünümü sayesinde konut bahçelerinden büyük ticari projelere kadar birçok alanda kullanılır.',
            sections=[
                ('Bahçe ve dış mekân', ['Bitki yataklarında toprağı örter, yabani otu azaltır ve nemi korur. Teraslarda ve avlularda bitkiler ve yapı malzemeleriyle birlikte sade bir düzen kurar.']),
                ('Villa, site ve otel projeleri', ['Ortak alanlarda ve girişlerde uzun ömürlü, bakımı kolay bir zemin sağlar. Otel ve restoran gibi ticari alanlarda kalıcı ve temsil gücü yüksek bir dış mekân oluşturur.']),
                ('Yürüyüş yolları', ['Su geçiren, doğal görünümlü ve kolay uygulanan bir yürüyüş yüzeyidir. Yollar için orta boyutlar (2–4 cm) ve 5–8 cm katman önerilir.']),
                ('Gabion, saksı ve havuz çevresi', ['Çelik kafeslerle duvar ve oturma birimleri yapılır; saksılarda toprağı düzenli tutar; havuz kenarlarında temiz ve ferah bir şerit oluşturur. Detaylar için [Gabion yazımıza](a:gabion) bakın.']),
                ('Doğru taşı bulun', ['Her uygulama için önerilen taşları [kullanım alanları](page:applications) sayfamızda bulabilirsiniz.']),
            ],
        ),
        en=dict(
            tag='Applications', title='Where are landscaping stones used?',
            desc='Where are decorative natural stones used, from gardens to hotels and from walkways to pool surrounds? Applications and recommendations.',
            intro='Thanks to low maintenance and a lasting look, natural pebbles are used everywhere from home gardens to large commercial projects.',
            sections=[
                ('Gardens and outdoor spaces', ['In planting beds they cover the soil, reduce weeds and keep moisture in. On terraces and courtyards they bring order alongside planting and building materials.']),
                ('Villas, residential and hotel projects', ['In shared areas and entrances they give a long-lasting, easy-care ground. At hotels, restaurants and other commercial sites they create a lasting outdoor finish that makes an impression.']),
                ('Walkways', ['A permeable, natural-looking walking surface that is easy to lay. For paths we recommend medium sizes (2–4 cm) in a 5–8 cm layer.']),
                ('Gabions, planters and pool surrounds', ['Steel cages become walls and seating; in planters the stone keeps the soil tidy; along pool edges it makes a clean, airy strip. See our [gabion article](a:gabion) for details.']),
                ('Find the right stone', ['Our [applications](page:applications) page lists the recommended stones for each use.']),
            ],
        ),
        ar=dict(
            tag='تطبيقات', title='ما هي مجالات استخدام أحجار تنسيق الحدائق؟',
            desc='أين تُستخدم أحجار الزينة الطبيعية، من الحدائق إلى الفنادق ومن ممرات المشاة إلى محيط المسابح؟ مجالات الاستخدام والتوصيات.',
            intro='بفضل قلة حاجتها للصيانة ومظهرها الدائم، تُستخدم الأحجار الطبيعية المستديرة في كل مكان، من حدائق المنازل إلى المشاريع التجارية الكبيرة.',
            sections=[
                ('الحدائق والمساحات الخارجية', ['في أحواض الزراعة تغطي التربة وتقلل الأعشاب وتحافظ على الرطوبة، وفي التراسات والأفنية تمنح تنظيماً بسيطاً مع النباتات ومواد البناء.']),
                ('مشاريع الفلل والمجمعات السكنية والفنادق', ['في المساحات المشتركة والمداخل توفر أرضية دائمة وسهلة العناية، وفي الفنادق والمطاعم والمنشآت التجارية تصنع مساحات خارجية دائمة تترك انطباعاً مميزاً.']),
                ('ممرات المشاة', ['سطح مشي طبيعي المظهر يسمح بتصريف الماء وسهل التنفيذ. ننصح للممرات بمقاسات متوسطة (2–4 سم) وبطبقة سماكتها 5–8 سم.']),
                ('سلال Gabion والأصص ومحيط المسابح', ['تتحول السلال الفولاذية إلى جدران ومقاعد، وفي الأصص تحافظ الأحجار على ترتيب التربة، وعلى حواف المسابح تصنع شريطاً نظيفاً ومريحاً. راجع [مقالنا عن Gabion](a:gabion) للتفاصيل.']),
                ('اعثر على الحجر المناسب', ['تجد الأحجار المقترحة لكل استخدام في صفحة [مجالات الاستخدام](page:applications).']),
            ],
        ),
    ),
    dict(
        id='gabion', date='2026-12-11', products=['granite', 'basalt', 'river-pebble'],
        slug={'tr': 'gabion-tasi-nedir', 'en': 'what-are-gabion-stones', 'ar': 'what-are-gabion-stones'},
        tr=dict(
            tag='Bilgi', title='Gabion taşı nedir, nerede kullanılır?',
            desc='Gabion nedir, Gabion duvar için hangi taş seçilmeli ve taş boyutu nasıl belirlenir? Gabion uygulamaları için pratik rehber.',
            intro='Gabion, çelik tel kafeslerin taşla doldurulmasıyla yapılan bir yapı sistemidir. Hem dekoratif hem de işlevsel olduğu için peyzajda giderek daha çok kullanılır.',
            sections=[
                ('Gabion nerede kullanılır?', ['İstinat duvarları, bahçe çitleri, oturma birimleri, saksı ve sınır duvarları ile dekoratif cephe detayları en yaygın uygulamalardır.']),
                ('Hangi taş seçilmeli?', ['Gabion taşı sert, dayanıklı ve dona karşı dirençli olmalıdır. [Granite](p:granite), [Bazalt](p:basalt) ve [River Pebble](p:river-pebble) bu uygulamalar için güçlü seçeneklerdir.']),
                ('Taş boyutu', ['Taş, kafesin tel aralığından büyük olmalıdır; aksi halde aralardan dökülür. Küçük tel aralıklı dekoratif kafesler ve saksılar için 6–10 cm boyut uygundur; büyük kafeslerde tel aralığına göre karar verin.']),
                ('Gabion kafes ambalajı', ['Taşlarımızı 1.000 kg’lık Gabion kafeslerde de teslim ediyoruz. Kafes istiflenebilir, açık alanda bekleyebilir ve sahada kullanılabilir. Ayrıntılar [ambalaj seçenekleri](page:packaging) sayfasında.']),
            ],
        ),
        en=dict(
            tag='Explainer', title='What are gabion stones and where are they used?',
            desc='What is a gabion, which stone should you choose for a gabion wall and how do you pick the stone size? A practical guide to gabion work.',
            intro='A gabion is a steel wire cage filled with stone. Because it is both decorative and practical, it is used more and more in landscaping.',
            sections=[
                ('Where are gabions used?', ['Retaining walls, garden fences, seating, planter and boundary walls, and decorative façade details are the most common applications.']),
                ('Which stone should you choose?', ['Gabion stone should be hard, durable and frost-resistant. [Granite](p:granite), [Basalt](p:basalt) and [River Pebble](p:river-pebble) are strong choices.']),
                ('Stone size', ['The stone must be larger than the cage’s mesh opening, or it will fall through. For decorative cages with a fine mesh and for planters, 6–10 cm works well; for larger cages, size the stone to the mesh.']),
                ('Gabion cage packing', ['We also deliver our stones in 1,000 kg gabion cages. They stack, can wait outdoors and can be used on site. See [packing options](page:packaging) for details.']),
            ],
        ),
        ar=dict(
            tag='تعريف', title='ما هي أحجار Gabion وأين تُستخدم؟',
            desc='ما هو Gabion، وأي حجر تختار لجدار Gabion، وكيف تحدد مقاس الحجر؟ دليل عملي لتطبيقات Gabion.',
            intro='Gabion سلة من الأسلاك الفولاذية تُملأ بالأحجار. ولأنها زخرفية وعملية في آن واحد، يزداد استخدامها في تنسيق الحدائق.',
            sections=[
                ('أين تُستخدم سلال Gabion؟', ['أكثر تطبيقاتها شيوعاً: الجدران الاستنادية وأسوار الحدائق والمقاعد وجدران الأحواض والحدود وتفاصيل الواجهات الزخرفية.']),
                ('أي حجر تختار؟', ['يجب أن يكون حجر Gabion صلباً ومتيناً ومقاوماً للصقيع. ويُعد [الغرانيت](p:granite) و[البازلت](p:basalt) و[ريفر بيبل](p:river-pebble) خيارات قوية.']),
                ('مقاس الحجر', ['يجب أن يكون الحجر أكبر من فتحات شبكة السلة وإلا تساقط منها. للسلال الزخرفية ذات الشبكة الضيقة وللأحواض يناسب مقاس 6–10 سم، أما السلال الكبيرة فاختر المقاس حسب فتحات الشبكة.']),
                ('التعبئة في سلال Gabion', ['نورّد أحجارنا أيضاً في سلال Gabion بسعة 1,000 كغ، تُرص وتبقى في الهواء الطلق ويمكن استخدامها في الموقع. التفاصيل في صفحة [خيارات التعبئة](page:packaging).']),
            ],
        ),
    ),
    dict(
        id='choosing-size', date='2026-12-11', products=['white-crystal', 'mix', 'pink'],
        slug={'tr': 'dogru-tas-boyutu-nasil-secilir', 'en': 'how-to-choose-pebble-size', 'ar': 'how-to-choose-pebble-size'},
        tr=dict(
            tag='Rehber', title='Doğal taşlar için doğru boyut nasıl seçilir?',
            desc='1–2, 2–4, 4–6 veya 6–10 cm: saksı, yol, bitki yatağı ve geniş alanlar için doğru çakıl taşı boyutunu seçin.',
            intro='Aynı taş, farklı boyutlarda bambaşka bir etki yaratır. Standart boyutlarımız 1–2, 2–4, 4–6 ve 6–10 cm’dir; hangisinin nereye uygun olduğu aşağıda.',
            sections=[
                ('1–2 cm', ['Saksı üstleri, küçük bitki yatakları ve ince detaylar için idealdir. Yüzeyi tamamen kapatır ve düzgün bir görünüm verir.']),
                ('2–4 cm', ['En çok yönlü boyuttur. Yürüyüş yolları, genel zemin örtüsü ve bahçe düzenlemeleri için iyi bir başlangıçtır.']),
                ('4–6 cm', ['Bitki yatakları, ağaç dipleri ve dekoratif alanlarda taşların tek tek fark edildiği daha belirgin bir doku sağlar.']),
                ('6–10 cm', ['Kenar şeritleri, geniş alanlar, su öğelerinin çevresi ve küçük tel aralıklı Gabion uygulamaları için uygundur. Yürüyüş yüzeyi olarak önerilmez.']),
                ('Seçerken dikkat', ['Katman kalınlığı, taş boyutunun en az iki katı olmalıdır; miktarı [metrekare rehberimizle](a:stone-per-m2) hesaplayabilirsiniz. Farklı bir boyuta ihtiyacınız varsa [bize yazın](page:contact).']),
            ],
        ),
        en=dict(
            tag='Guide', title='How to choose the right size of natural pebbles',
            desc='1–2, 2–4, 4–6 or 6–10 cm: choose the right pebble size for pots, paths, planting beds and large areas.',
            intro='The same stone creates a very different effect in different sizes. Our standard sizes are 1–2, 2–4, 4–6 and 6–10 cm; here is what each one suits.',
            sections=[
                ('1–2 cm', ['Ideal on top of pots, in small planting beds and for fine details. It covers the surface fully and looks neat.']),
                ('2–4 cm', ['The most versatile size. A good starting point for walkways, general ground cover and garden layouts.']),
                ('4–6 cm', ['Gives a bolder texture in planting beds, around trees and in decorative areas, where individual stones stand out.']),
                ('6–10 cm', ['Suits border strips, large areas, the edges of water features and gabions with a fine mesh. Not recommended as a walking surface.']),
                ('When choosing', ['The layer should be at least twice as deep as the stone size; work out the amount with our [per-square-metre guide](a:stone-per-m2). Need a different size? [Contact us](page:contact).']),
            ],
        ),
        ar=dict(
            tag='دليل', title='كيف تختار المقاس المناسب للأحجار الطبيعية؟',
            desc='1–2 أو 2–4 أو 4–6 أو 6–10 سم: اختر مقاس الحصى المناسب للأصص والممرات وأحواض الزراعة والمساحات الكبيرة.',
            intro='الحجر نفسه يعطي تأثيراً مختلفاً تماماً بمقاسات مختلفة. مقاساتنا القياسية هي 1–2 و2–4 و4–6 و6–10 سم، وإليك ما يناسب كلاً منها.',
            sections=[
                ('1–2 سم', ['مثالي فوق تربة الأصص وفي أحواض الزراعة الصغيرة وللتفاصيل الدقيقة، إذ يغطي السطح بالكامل ويمنح مظهراً مرتباً.']),
                ('2–4 سم', ['المقاس الأكثر تنوعاً في الاستخدام، وبداية جيدة لممرات المشاة والتغطية العامة للأرض وتنسيق الحدائق.']),
                ('4–6 سم', ['يمنح ملمساً أوضح في أحواض الزراعة وحول الأشجار والمساحات الزخرفية، حيث تبرز كل حجرة على حدة.']),
                ('6–10 سم', ['مناسب للشرائط الحدّية والمساحات الكبيرة وحواف العناصر المائية وسلال Gabion ذات الشبكة الضيقة، ولا يُنصح به كسطح للمشي.']),
                ('عند الاختيار', ['يجب أن تكون سماكة الطبقة ضعف مقاس الحجر على الأقل، ويمكنك حساب الكمية من خلال [دليل الكمية لكل متر مربع](a:stone-per-m2). تحتاج مقاساً مختلفاً؟ [تواصل معنا](page:contact).']),
            ],
        ),
    ),
]
