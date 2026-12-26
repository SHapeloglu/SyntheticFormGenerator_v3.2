"""Kart metinlerinin geniş kelime havuzları (OCR eğitiminde kelime çeşidi için).

Neden: model eğitimde gördüğü metni ~%64, görmediğini ~%27 doğru okuyor; eski listelerde 20 meslek ve 6 işveren vardı.
Kurallar: firma adları UYDURMADIR; metinler kutuya sığacak kadar kısadır (tests/test_kelime_havuzu.py denetler).
"Normal / NFM / Doğal" gibi kısa kalıplar burada değil: onların sıklığı data_generator.py'de aynı kalır.
"""

# sektör → (meslek, yaptığı iş, bölüm)
ISLER: dict[str, list[tuple[str, str, str]]] = {
    "Gıda": [
        ("Gıda Teknikeri", "Kalite kontrol", "Kalite"), ("Paketleme İşçisi", "Paketleme", "Paketleme"),
        ("Hamur Ustası", "Hamur yoğurma", "İmalat"), ("Pastacı", "Pasta süsleme", "Pastane"),
        ("Dolum Operatörü", "Şişe dolumu", "Dolum Hattı"), ("Süt Kabul Görevlisi", "Süt analizi", "Süt Kabul"),
        ("Soğuk Hava Deposu İşçisi", "Ürün istifleme", "Soğuk Depo"), ("Gıda Mühendisi", "Üretim takibi", "AR-GE"),
    ],
    "Tekstil": [
        ("Dikiş Makinesi Operatörü", "Dikiş", "Dikimhane"), ("Overlokçu", "Overlok", "Dikimhane"),
        ("Kesimci", "Kumaş kesimi", "Kesimhane"), ("Ütücü", "Son ütü", "Ütü Paket"),
        ("Modelist", "Kalıp çıkarma", "Modelhane"), ("Dokumacı", "Dokuma tezgâhı", "Dokuma"),
        ("Boyahane İşçisi", "Kumaş boyama", "Boyahane"), ("Konfeksiyon İşçisi", "İplik temizleme", "Kalite Kontrol"),
    ],
    "Metal": [
        ("Kaynakçı", "Gazaltı kaynağı", "Kaynakhane"), ("Tornacı", "Torna", "Talaşlı İmalat"),
        ("CNC Operatörü", "Parça işleme", "CNC Atölyesi"), ("Frezeci", "Freze", "Talaşlı İmalat"),
        ("Pres Operatörü", "Sac bükme", "Preshane"), ("Dökümcü", "Kalıba döküm", "Dökümhane"),
        ("Taşlama İşçisi", "Çapak alma", "Taşlama"), ("Montaj İşçisi", "Vida sıkma", "Montaj Hattı"),
    ],
    "İnşaat": [
        ("Duvarcı", "Tuğla örme", "Şantiye"), ("Kalıpçı", "Ahşap kalıp", "Kaba İnşaat"),
        ("Demirci", "Demir bağlama", "Kaba İnşaat"), ("Sıvacı", "İç cephe sıva", "İnce İşler"),
        ("Fayans Ustası", "Seramik döşeme", "İnce İşler"), ("Vinç Operatörü", "Kule vinç", "Şantiye"),
        ("İskele Kurulum İşçisi", "İskele kurma", "Dış Cephe"), ("Boyacı", "Badana", "İnce İşler"),
    ],
    "Lojistik": [
        ("Kurye", "Paket dağıtımı", "Dağıtım"), ("Tır Şoförü", "Uzun yol taşıma", "Nakliye"),
        ("Yükleme İşçisi", "Araç yükleme", "Rampa"), ("Depo Sayım Elemanı", "Barkod okutma", "Stok"),
        ("Gümrük Elemanı", "Evrak takibi", "Gümrük"), ("Filo Sorumlusu", "Araç planlama", "Filo"),
    ],
    "Turizm": [
        ("Aşçı", "Sıcak yemek", "Mutfak"), ("Garson", "Masa servisi", "Restoran"),
        ("Kat Görevlisi", "Oda temizliği", "Kat Hizmetleri"), ("Resepsiyonist", "Misafir girişi", "Ön Büro"),
        ("Bulaşıkçı", "Bulaşık yıkama", "Mutfak"), ("Bellboy", "Bagaj taşıma", "Ön Büro"),
        ("Barista", "Kahve hazırlama", "Kafeterya"), ("Cankurtaran", "Havuz gözetimi", "Havuz"),
    ],
    "Sağlık": [
        ("Hemşire", "Hasta bakımı", "Dahiliye Servisi"), ("Laborant", "Kan alma", "Laboratuvar"),
        ("Hasta Bakıcı", "Hasta taşıma", "Yoğun Bakım"), ("Eczane Teknisyeni", "İlaç hazırlama", "Eczane"),
        ("Radyoloji Teknikeri", "Film çekimi", "Radyoloji"), ("Tıbbi Sekreter", "Randevu kaydı", "Poliklinik"),
    ],
    "Hizmet": [
        ("Muhasebeci", "Fatura işleme", "Muhasebe"), ("Çağrı Merkezi Elemanı", "Müşteri arama", "Çağrı Merkezi"),
        ("Bahçıvan", "Çim biçme", "Peyzaj"), ("Elektrikçi", "Pano bakımı", "Teknik Servis"),
        ("Tesisatçı", "Su tesisatı", "Teknik Servis"), ("Bilgisayar Teknisyeni", "Ağ kurulumu", "Bilgi İşlem"),
        ("İnsan Kaynakları Uzmanı", "Özlük işleri", "İnsan Kaynakları"), ("Sekreter", "Yazışma", "İdari İşler"),
        ("Kuaför", "Saç kesimi", "Salon"), ("Çaycı", "Çay servisi", "Ofis Hizmetleri"),
    ],
    "Kimya": [
        ("Kimyager", "Numune analizi", "Laboratuvar"), ("Enjeksiyon Operatörü", "Plastik basım", "Enjeksiyon"),
        ("Karışım Operatörü", "Hammadde tartımı", "Reaktör"), ("Etiketleme İşçisi", "Etiket basma", "Ambalaj"),
        ("Bakım Teknisyeni", "Pompa bakımı", "Bakım Onarım"), ("İş Güvenliği Uzmanı", "Saha denetimi", "İSG"),
    ],
    "Tarım": [
        ("Sera İşçisi", "Fide dikimi", "Sera"), ("Traktör Şoförü", "Tarla sürme", "Tarla"),
        ("Ziraat Teknikeri", "İlaçlama", "Bitki Koruma"), ("Zeytin İşçisi", "Zeytin toplama", "Hasat"),
        ("Hayvan Bakıcısı", "Süt sağımı", "Ahır"), ("Kümes İşçisi", "Yumurta toplama", "Kümes"),
    ],
}

_FIRMA_ON = [
    "Akçınar", "Altınbaşak", "Beyazdağ", "Çağlayan", "Denizkent", "Doruktepe", "Egemar", "Gökçebey", "Gülpınar", "Güneşli",
    "Işıldar", "İnciova", "Karaçam", "Kızılırmak", "Kuzeyyıldız", "Mertoğlu", "Ovabaşı", "Özgüven", "Pamukova", "Şahinler",
    "Taşköprü", "Uçarlar", "Ünalan", "Yeşilvadi", "Yıldıztepe", "Zümrüt",
]
_FIRMA_TUR = {
    "Gıda": ["Gıda", "Un", "Süt Ürünleri"], "Tekstil": ["Tekstil", "Konfeksiyon", "İplik"], "Metal": ["Metal", "Makine", "Döküm"],
    "İnşaat": ["İnşaat", "Yapı", "Mimarlık"], "Lojistik": ["Lojistik", "Nakliyat", "Kargo"], "Turizm": ["Otel", "Turizm", "Restoran"],
    "Sağlık": ["Sağlık", "Tıp Merkezi", "Medikal"], "Hizmet": ["Danışmanlık", "Temizlik", "Teknik Servis"],
    "Kimya": ["Kimya", "Plastik", "Boya"], "Tarım": ["Tarım", "Seracılık", "Zeytincilik"],
}
_FIRMA_SON = ["Ltd. Şti.", "A.Ş.", "San. Tic. A.Ş.", "Tic. Ltd. Şti."]


def yeni_isveren(rng) -> tuple[str, str]:
    """(uydurma firma ünvanı, sektör)."""
    sektor = rng.choice(list(ISLER))
    return f"{rng.choice(_FIRMA_ON)} {rng.choice(_FIRMA_TUR[sektor])} {rng.choice(_FIRMA_SON)}", sektor


def onceki_isyeri(rng) -> str:
    """Önceki işler kutusu dar: ünvan eki yazılmaz."""
    sektor = rng.choice(list(ISLER))
    return f"{rng.choice(_FIRMA_ON)} {_FIRMA_TUR[sektor][0]}"


# il → ilçeler (İzmir dışındaki adresler; doğum yeri olarak da kullanılır)
ILCELER: dict[str, list[str]] = {
    "Manisa": ["Akhisar", "Turgutlu", "Salihli", "Soma"], "Aydın": ["Kuşadası", "Söke", "Nazilli", "Didim"],
    "Denizli": ["Pamukkale", "Çivril", "Acıpayam"], "Muğla": ["Bodrum", "Fethiye", "Milas", "Marmaris"],
    "Bursa": ["Nilüfer", "Osmangazi", "İnegöl", "Gemlik"], "Balıkesir": ["Bandırma", "Edremit", "Ayvalık"],
    "Ankara": ["Çankaya", "Keçiören", "Sincan", "Polatlı"], "İstanbul": ["Kadıköy", "Ümraniye", "Bağcılar", "Tuzla"],
    "Kocaeli": ["Gebze", "Körfez", "Gölcük"], "Antalya": ["Alanya", "Manavgat", "Kepez"],
    "Adana": ["Seyhan", "Ceyhan", "Yüreğir"], "Konya": ["Selçuklu", "Ereğli", "Akşehir"],
    "Gaziantep": ["Şahinbey", "Nizip"], "Kayseri": ["Melikgazi", "Develi"], "Samsun": ["Atakum", "Bafra", "Çarşamba"],
    "Trabzon": ["Akçaabat", "Of", "Araklı"], "Eskişehir": ["Tepebaşı", "Sivrihisar"], "Tekirdağ": ["Çorlu", "Çerkezköy"],
}
DOGUM_YERLERI = sorted({ilce for v in ILCELER.values() for ilce in v} | set(ILCELER) | {
    "Adıyaman", "Amasya", "Artvin", "Bilecik", "Bingöl", "Bitlis", "Bolu", "Burdur", "Çanakkale", "Çankırı", "Çorum", "Edirne",
    "Elazığ", "Erzincan", "Giresun", "Gümüşhane", "Hakkâri", "Hatay", "Isparta", "Mersin", "Kastamonu", "Kırklareli", "Kırşehir",
    "Malatya", "Kahramanmaraş", "Nevşehir", "Niğde", "Ordu", "Rize", "Sakarya", "Siirt", "Sinop", "Sivas", "Tokat", "Tunceli",
    "Van", "Yozgat", "Zonguldak", "Aksaray", "Bayburt", "Karaman", "Kırıkkale", "Batman", "Şırnak", "Bartın", "Ardahan", "Iğdır",
    "Yalova", "Karabük", "Kilis", "Osmaniye", "Düzce",
})

# data_generator.EXAM_FIELDS'e eklenir ("minimal" kalıplar bilerek genişletilmez)
MUAYENE_EK: dict[str, dict[str, list[str]]] = {
    "muayene_goz": {
        "normal": ["Pupiller izokorik", "Işık refleksi var", "Lens kullanıyor"],
        "detailed": ["Göz hareketleri serbest, pupiller eşit", "Renk görme testi olağan bulundu"],
        "abnormal": ["Pterjium (sol)", "Hipermetrop", "Şaşılık öyküsü", "Katarakt başlangıcı"]},
    "muayene_kbb": {
        "normal": ["Kulak zarları sağlam", "Boğaz temiz", "Burun açık"],
        "detailed": ["Kulak zarları sağlam, boğaz temiz", "Boyunda lenf bezi ele gelmedi"],
        "abnormal": ["Zar perforasyonu", "Konka hipertrofisi", "Alerjik rinit", "Ses kısıklığı"]},
    "muayene_deri": {
        "normal": ["Döküntü yok", "Cilt temiz", "Renk olağan"],
        "detailed": ["Döküntü, morluk veya yara saptanmadı", "Saçlı deri ve tırnaklar sağlıklı"],
        "abnormal": ["Vitiligo", "Tırnak mantarı", "Sedef plakları", "Yanık izi (sağ el)"]},
    "muayene_kardiyovaskuler": {
        "normal": ["Nabız düzenli", "Üfürüm duyulmadı", "Ödem yok"],
        "detailed": ["Nabız dolgun ve düzenli, ödem yok", "Periferik nabızlar iki yanlı alınıyor"],
        "abnormal": ["Ayak bileğinde ödem", "Bradikardik", "Erken vuru", "Baypas skarı"]},
    "muayene_solunum": {
        "normal": ["Göğüs simetrik", "Hışıltı yok", "Solunum rahat"],
        "detailed": ["Göğüs simetrik, hışıltı duyulmadı", "Her iki akciğer eşit havalanıyor"],
        "abnormal": ["Hışıltı mevcut", "Sağda ses azalması", "Kuru öksürük", "Fıçı göğüs"]},
    "muayene_sindirim": {
        "normal": ["Karın yumuşak", "Kitle yok", "Dalak ele gelmez"],
        "detailed": ["Karın yumuşak, karaciğer ele gelmiyor", "Barsak alışkanlığı düzenli, kitle yok"],
        "abnormal": ["Kasık fıtığı (sağ)", "Hemoroid öyküsü", "Hepatomegali", "Safra kesesi ameliyatlı"]},
    "muayene_urogenital": {
        "normal": ["İdrar yakınması yok", "Taş öyküsü yok"],
        "detailed": ["Böbrek bölgesinde duyarlılık saptanmadı", "İdrar yaparken yanma tarif etmiyor"],
        "abnormal": ["Varikosel (sol)", "Sık idrara çıkma", "Tek böbrek", "Gece işemesi"]},
    "muayene_kas_iskelet": {
        "normal": ["Yürüyüş düzgün", "Şişlik yok", "Kavrama güçlü"],
        "detailed": ["Yürüyüş düzgün, eklemlerde şişlik yok", "Omuz ve dirsekler ağrısız hareketli"],
        "abnormal": ["Omuzda kısıtlılık", "Düz taban", "Parmak ampütasyonu", "Kifoz", "Karpal tünel"]},
    "muayene_norolojik": {
        "normal": ["Denge normal", "Duyu kusuru yok", "Yürüyüş olağan"],
        "detailed": ["Denge ve koordinasyon testleri olağan", "Duyu ve kuvvet kaybı tespit edilmedi"],
        "abnormal": ["Baş dönmesi", "Yüz felci izi", "Sol elde uyuşma", "Denge bozuk"]},
    "muayene_psikiyatrik": {
        "normal": ["Sakin, uyumlu", "Uykusu düzenli", "Dikkati yeterli"],
        "detailed": ["Sorulara uygun yanıt verdi, sakin", "Uyku ve iştahı düzenli, uyumlu"],
        "abnormal": ["Uyku bozukluğu", "Panik atak öyküsü", "Gergin görünüm"]},
    "muayene_diger": {
        "normal": ["Bulgu saptanmadı", "Genel durum iyi"],
        "detailed": ["Genel durumu iyi, ateşi yok", "Lenf bezi büyümesi saptanmadı"],
        "abnormal": ["Guatr", "Aşırı zayıf", "Protez diş", "Solukluk"]},
}
KANAAT_EK: dict[str, list[str]] = {
    "İşe giriş": ["Kulaklıkla çalışması uygundur", "Maske ile çalışabilir", "Tek başına çalıştırılmamalı", "Gürültülü işte çalışamaz",
                  "Tozlu ortamda çalışamaz", "Sürücülük yapabilir"],
    "Periyodik": ["Göz muayenesi önerildi", "Kilo vermesi önerildi", "Altı ay sonra tekrar görülsün", "İşine devam edebilir",
                  "İşitme testi tekrarlanmalı", "Tansiyon takibi gerekli"],
    "İş değişikliği": ["Masa başı işe uygundur", "Depoda çalışabilir", "Araç kullanmaya uygun"],
    "İşe dönüş": ["İki hafta hafif iş verilmeli", "Tam iyileşmiş, çalışabilir", "Kısmi süreli başlayabilir"],
}
