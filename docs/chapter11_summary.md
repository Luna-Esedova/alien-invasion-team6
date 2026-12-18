# Fəsil 11: Kodun Test Edilməsi (Xülasə və Tətbiq Planı)

## 1. Məqsəd
Avtomatlaşdırılmış testləşdirmə proqram koda yeni funksiyalar (məsələn, yeni yadplanetli tipləri, səviyyələr və ya xal sistemi) əlavə edildikdə köhnə mexanikaların pozulmadığına zəmanət verir. Bu, hər dəfə oyunu əllə işə salıb yoxlamaq məcburiyyətini aradan qaldırır və reqressiya xətalarını dərhal üzə çıxarır.

## 2. Əsas Terminlər
- **Unit Test (Vahid Testi):** Kodun tək bir funksiyasının və ya metodunun müstəqil şəkildə düzgün işlədiyini yoxlayır.
- **Test Case (Test Dəsti):** Bir sinfin və ya modulun müxtəlif ssenarilərdə davranışını yoxlayan unit testlər toplusudur.
- **Full Coverage (Tam Əhatə):** Testlərin proqramdakı bütün mümkün kod yollarını və kənar halları (edge cases) əhatə etməsidir.
- **unittest.TestCase:** Python-un standart test modulundan törəyən əsas test sinfidir.
- **setUp():** Hər bir test metodundan əvvəl avtomatik işə düşərək obyektləri (Settings, GameStats və s.) bir dəfə hazırlayan metoddur.
- **Assert Metodları:** `assertEqual`, `assertNotEqual`, `assertTrue`, `assertFalse`, `assertIn`, `assertNotIn`.

## 3. Kitabdakı Nümunələrin Analizi
- **Funksiya Testi (`get_formatted_name`):** Parametrlər optional edildikdə köhnə testlərin keçməsi, yanlış parametr sayında isə testin `TypeError` verməsi nümayiş etdirilir. Test failing verdikdə testin özü deyil, əsas kod düzəldilməlidir.
- **Sinif Testi (`AnonymousSurvey`):** `setUp()` istifadə edərək tək və çoxlu cavabların `assertIn` vasitəsilə siyahıda saxlanılması yoxlanılır.

## 4. "Alien Invasion" Üçün Tətbiq Planı
1. `Settings.increase_speed()` metodunun sürətləri və xal əmsalını düzgün artırmasını yoxlamaq.
2. `GameStats.reset_stats()` metodunun oyun sıfırlandıqda dəyərləri başlanğıc halına gətirməsini yoxlamaq.
3. `Button` və `Scoreboard` siniflərinin xətasız yaradılmasını yoxlamaq.
4. "Əkiz Rənglər və Sürpriz Kristal" ssenarisinin (hədəf top `+1`, səhv top `-1` / qoruyucu, kristal `+2`, bomba `-2`, `GAME OVER`, `CONGRATULATIONS`) doğruluğunu yoxlamaq.
