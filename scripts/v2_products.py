"""Product page texts for the v2 site, per language. Edit here, then run python scripts/build_v2.py.

uses: indices into each language's `apps` list in build_v2.T
  0 garden, 1 outdoor design, 2 villas, 3 hotels, 4 walkways, 5 gabion, 6 planters, 7 pools, 8 architecture
similar: ids of related stones shown at the bottom of the page
"""

# Folder name for product pages in each language's address (/tr/urunler/white-crystal/).
FOLDER = {'tr': 'urunler', 'en': 'products', 'ar': 'products'}

PAGE = {
    'tr': dict(
        seoTitle='{name} Çakıl Taşı ({colour}) | Toptan Doğal Dekoratif Taş | Time Global Stone',
        crumbs=['Ana sayfa', 'Ürünlerimiz'],
        props='Özellikler', pColour='Renk', pShape='Şekil', pSurface='Yüzey', pOrigin='Menşe', pMade='Üretim',
        shape='Yuvarlak, tamburda işlenmiş', surface='Doğal, parlatılmış', origin='Türkiye', made='Kendi tesisimiz, Bursa',
        sizes='Mevcut boyutlar', sizesNote='Farklı bir boyuta ihtiyacınız varsa bize yazın.',
        packing='Ambalaj seçenekleri', uses='Kullanım alanları', examples='Uygulama örnekleri', examplePh='Uygulama fotoğrafı',
        quote='Bu ürün için teklif isteyin', whatsapp='WhatsApp ile sorun',
        waText='Merhaba, {name} ({code}) için fiyat teklifi almak istiyorum.',
        similar='Benzer ürünler', allProducts='Tüm ürünler', photoNote='Gerçek ürün fotoğrafı, renkler düzenlenmemiştir.',
    ),
    'en': dict(
        seoTitle='{name} Pebbles ({colour}) | Wholesale Natural Decorative Stone from Turkey | Time Global Stone',
        crumbs=['Home', 'Products'],
        props='Properties', pColour='Colour', pShape='Shape', pSurface='Surface', pOrigin='Origin', pMade='Produced at',
        shape='Rounded, tumbled', surface='Natural, polished', origin='Turkey', made='Our own plant, Bursa',
        sizes='Available sizes', sizesNote='Need a different size? Ask us.',
        packing='Packing options', uses='Applications', examples='Application examples', examplePh='Application photo',
        quote='Request a quote for this stone', whatsapp='Ask on WhatsApp',
        waText='Hello, I would like a price quote for {name} ({code}).',
        similar='Similar stones', allProducts='All products', photoNote='Real product photo, colours not edited.',
    ),
    'ar': dict(
        seoTitle='حصى {name} ({colour}) | أحجار زينة طبيعية بالجملة من تركيا | تايم غلوبال ستون',
        crumbs=['الرئيسية', 'منتجاتنا'],
        props='الخصائص', pColour='اللون', pShape='الشكل', pSurface='السطح', pOrigin='بلد المنشأ', pMade='مكان الإنتاج',
        shape='مستدير، مدوَّر آلياً', surface='طبيعي، مصقول', origin='تركيا', made='منشأتنا في بورصة',
        sizes='المقاسات المتوفرة', sizesNote='تحتاج مقاساً مختلفاً؟ تواصل معنا.',
        packing='خيارات التعبئة والتغليف', uses='مجالات الاستخدام', examples='أمثلة على التطبيقات', examplePh='صورة تطبيق',
        quote='اطلب عرض سعر لهذا المنتج', whatsapp='اسأل عبر واتساب',
        waText='مرحباً، أرغب في عرض سعر لـ {name} ({code}).',
        similar='منتجات مشابهة', allProducts='جميع المنتجات', photoNote='صورة حقيقية للمنتج، دون تعديل الألوان.',
    ),
}

PRODUCT_TEXT = {
    'white-crystal': dict(
        uses=[0, 1, 2, 3, 6, 7, 8], similar=['pink', 'river-pebble', 'granite', 'mix'],
        tr='Parlak beyaz renkli, yuvarlak ve parlatılmış doğal taş. Yeşil bitkilerle güçlü bir kontrast oluşturur; bahçe yollarında, havuz çevresinde ve modern peyzaj projelerinde en çok tercih edilen taşlarımızdandır.',
        en='A bright white, rounded and polished natural stone. It contrasts strongly with green planting and is one of our most requested stones for garden paths, pool surrounds and modern landscape projects.',
        ar='حجر طبيعي أبيض ناصع، مستدير ومصقول. يمنح تبايناً قوياً مع النباتات الخضراء، وهو من أكثر أحجارنا طلباً لممرات الحدائق ومحيط أحواض السباحة ومشاريع تنسيق الحدائق الحديثة.',
    ),
    'black-storm': dict(
        uses=[0, 1, 2, 3, 6, 8], similar=['basalt', 'granite', 'mix', 'white-crystal'],
        tr='Siyah zemin üzerinde beyaz damarlara sahip, karakterli bir doğal taş. Modern bahçelerde, saksılarda ve mimari detaylarda dikkat çekici bir görünüm sağlar.',
        en='A natural stone with white veins on a black base, full of character. It gives a striking look in modern gardens, planters and architectural details.',
        ar='حجر طبيعي بخلفية سوداء تتخللها عروق بيضاء، ذو طابع مميز. يمنح مظهراً لافتاً في الحدائق الحديثة والأصص والتفاصيل المعمارية.',
    ),
    'maroon': dict(
        uses=[0, 1, 2, 6, 8], similar=['pink', 'rainbow', 'mix', 'granite'],
        tr='Sıcak bordo tonlarında yuvarlak doğal taş. Beyaz ve gri taşlarla birlikte kullanıldığında bahçe tasarımına renk ve derinlik katar.',
        en='A rounded natural stone in warm burgundy tones. Paired with white or grey stones, it adds colour and depth to a garden design.',
        ar='حجر طبيعي مستدير بدرجات العنابي الدافئة. عند دمجه مع الأحجار البيضاء أو الرمادية يضيف لوناً وعمقاً لتصميم الحديقة.',
    ),
    'granite': dict(
        uses=[0, 1, 3, 4, 5, 8], similar=['black-storm', 'river-pebble', 'basalt', 'white-crystal'],
        tr='Gri benekli, dayanıklı doğal taş. Doğal ve sade görünümüyle yürüyüş yollarında, ticari alanlarda ve Gabion uygulamalarında uzun ömürlü bir çözümdür.',
        en='A durable natural stone with grey speckles. Its calm, natural look makes it a long-lasting choice for walkways, commercial sites and gabion work.',
        ar='حجر طبيعي متين بنقوش رمادية. مظهره الطبيعي الهادئ يجعله خياراً طويل الأمد لممرات المشاة والمنشآت التجارية وتطبيقات سلال Gabion.',
    ),
    'rainbow': dict(
        uses=[0, 1, 2, 6, 7, 8], similar=['mix', 'green-angel', 'maroon', 'river-pebble'],
        tr='Katmanlı, çok renkli dokusuyla her taşı farklı görünen doğal bir taş. Dekoratif bahçelerde ve havuz çevrelerinde canlı bir etki yaratır.',
        en='A banded, multicoloured stone where no two pieces look alike. It brings a lively effect to decorative gardens and pool surrounds.',
        ar='حجر طبيعي متعدد الألوان بطبقات متداخلة، فلا تتشابه قطعتان منه. يمنح الحدائق الزخرفية ومحيط أحواض السباحة لمسة حيوية.',
    ),
    'green-angel': dict(
        uses=[0, 1, 2, 6, 8], similar=['rainbow', 'mix', 'white-crystal', 'river-pebble'],
        tr='Yeşil ve beyaz tonların buluştuğu doğal taş. Bitkilerle uyumlu rengi sayesinde doğal görünümlü bahçe ve saksı düzenlemeleri için idealdir.',
        en='A natural stone where green and white tones meet. Its colour sits well with planting, making it ideal for natural-looking gardens and planters.',
        ar='حجر طبيعي تمتزج فيه درجات الأخضر والأبيض. لونه منسجم مع النباتات، مما يجعله مثالياً للحدائق ذات الطابع الطبيعي والأصص.',
    ),
    'basalt': dict(
        uses=[0, 1, 3, 4, 5, 7, 8], similar=['black-storm', 'granite', 'ponza', 'river-pebble'],
        tr='Koyu siyah renkte, yoğun ve dayanıklı bazalt taşı. Beyaz taşlarla kontrast oluşturmak, yürüyüş yolları ve Gabion uygulamaları için güçlü bir seçimdir.',
        en='A dense, durable basalt stone in deep black. A strong choice for contrast with white stones, for walkways and for gabion applications.',
        ar='حجر بازلت أسود داكن، كثيف ومتين. خيار قوي لإبراز التباين مع الأحجار البيضاء، ولممرات المشاة وتطبيقات سلال Gabion.',
    ),
    'pink': dict(
        uses=[0, 1, 2, 6, 7, 8], similar=['maroon', 'white-crystal', 'mix', 'rainbow'],
        tr='Yumuşak pembe tonlarında yuvarlak doğal taş. Villa bahçelerinde, saksılarda ve dekoratif alanlarda sıcak ve zarif bir görünüm sağlar.',
        en='A rounded natural stone in soft pink tones. It gives villa gardens, planters and decorative areas a warm, elegant look.',
        ar='حجر طبيعي مستدير بدرجات وردية ناعمة. يمنح حدائق الفلل والأصص والمساحات الزخرفية مظهراً دافئاً وأنيقاً.',
    ),
    'mix': dict(
        uses=[0, 1, 2, 4, 6, 8], similar=['rainbow', 'river-pebble', 'maroon', 'pink'],
        tr='Farklı renklerdeki taşların karışımından oluşan doğal çakıl. Geniş alanlarda canlı ve doğal bir görünüm isteyen projeler için uygundur.',
        en='A natural blend of stones in different colours. Suited to projects that want a lively, natural look across larger areas.',
        ar='مزيج طبيعي من أحجار بألوان مختلفة. مناسب للمشاريع التي تبحث عن مظهر حيوي وطبيعي في المساحات الكبيرة.',
    ),
    'river-pebble': dict(
        uses=[0, 1, 2, 3, 4, 5, 7], similar=['mix', 'granite', 'white-crystal', 'rainbow'],
        tr='Doğal dere tonlarında, yumuşak hatlı çakıl taşı. Doğal peyzaj, yürüyüş yolları, su öğeleri ve Gabion duvarlar için çok yönlü bir seçimdir.',
        en='A smooth pebble in natural river tones. A versatile choice for natural landscaping, walkways, water features and gabion walls.',
        ar='حصى ناعم بألوان نهرية طبيعية. خيار متعدد الاستخدامات لتنسيق الحدائق الطبيعية وممرات المشاة والعناصر المائية وجدران Gabion.',
    ),
    'ponza': dict(
        uses=[0, 1, 6, 8], similar=['basalt', 'river-pebble', 'granite', 'mix'],
        shape={'tr': 'Gözenekli, hafif', 'en': 'Porous, lightweight', 'ar': 'مسامي وخفيف الوزن'},
        surface={'tr': 'Doğal', 'en': 'Natural', 'ar': 'طبيعي'},
        tr='Hafif ve gözenekli doğal pomza taşı. Suyu tutup havalandırmayı artırdığı için saksı ve bitki düzenlemelerinde, ayrıca dekoratif yüzeylerde kullanılır.',
        en='A light, porous natural pumice stone. It holds water and improves aeration, so it is used in pots and planting as well as on decorative surfaces.',
        ar='حجر خفاف طبيعي خفيف ومسامي. يحتفظ بالماء ويحسّن تهوية التربة، لذلك يُستخدم في الأصص وتنسيق النباتات وكذلك في الأسطح الزخرفية.',
    ),
}
