# Oyun Ssenarisi Sənədi — "Cosmic Defense: UFOs, Asteroids & Energy Shields"

**Layihə:** Alien Invasion (Mərhələ 2) — Team 6  
**Məsul Üzv:** Filiz Panahova (Rol 3) & Asmar Asadova (Rol 1)

---

## 1. Ssenarinin Təsviri və Məqsədi
Bu ssenari klassik *Alien Invasion* oyununa qərarvermə, resurs idarəetməsi və risk analizi mexanikaları əlavə edir. Oyunçu kosmik gəmisini idarə edərək düşmən UFO-ları məhv etməli, eyni zamanda təhlükəli alovlu qayalardan (asteroidlərdən) yayınmalı və faydalı kosmik kapsulları toplamalıdır.

### Oyun Qaydaları və Obyektlər
1. **Düşmən UFO (`assets/ufo`):** Lazerlə vurulduqda **`+50` xal** qazandırır.
2. **Alovlu Qaya / Asteroid (`assets/rock`):** Təhlükəli maneədir — ona atəş açmaq və ya gəmi ilə toxunmaq **`-1` Can** itkisinə səbəb olur.
3. **Kosmik Ürək (`assets/heart`):** Gəmi ilə tutulduqda (və ya vurulduqda) **`+1` Can** bərpa edir (maksimum 3 cana qədər).
4. **Yaşıl Qalxan Kapsulu (`assets/pod`):** Nadir hallarda peyda olur; alındıqda gəmi ətrafında **20 saniyəlik Qoruyucu Qalxan (`Shield: ON`)** aktivləşdirir. Qalxan aktiv olduqda qayaya dəymək canı azaltmır, lakin qalxan zərbəni udaraq sönür (və ya 20 saniyə tamam olduqda avtomatik bitir).
5. **Qələbə və Növbəti Səviyyə (`Next Level`):** Hər səviyyədə hədəf **`1000` xal**dır. Hədəfə çatdıqda ekranda **`CONGRATULATIONS!`** mesajı və **`Next Level`** düyməsi açılır. Növbəti səviyyədə oyunun sürəti `10%` artır (`increase_speed()`) və ekrandakı qayaların sıxlığı çoxalır.

---

## 2. Oyunçu Üçün 1 Dəqiqəlik Qısa Təlimat
* **Hərəkət:** Sol (`←`) və Sağ (`→`) ox düymələri ilə gəmini idarə edin.
* **Atəş:** `Space` düyməsi ilə yalnız **UFO-lara** atəş açın (`+50` xal).
* **Diqqət:** **Alovlu qayalara** atəş açmayın və onlardan yayının (`-1` can).
* **Bonuslar:** **Ürəkləri** toplayaraq canınızı artırın, **Yaşıl Podları** tutaraq 20 saniyəlik qoruyucu qalxan qazanın.
* **Məqsəd:** Canlarınız (`3/3`) bitmədən `1000` xala çatın və daha çətin səviyyələrə keçin!

---

## 3. Pedaqoji Əsaslandırma (Bloom Taksonomiyası)
Oyun mexanikası oyunçuda aşağıdakı yüksək səviyyəli düşünmə bacarıqlarını formalaşdırır:
* **Təhlil Etmə (Analyze):** Oyunçu ekrana eyni anda düşən 4 fərqli obyekti (UFO, Qaya, Ürək, Pod) saniyələr içində vizual olaraq fərqləndirir və hansına atəş açıb, hansından yayınmalı olduğunu analiz edir.
* **Qiymətləndirmə (Evaluate):** Oyunçu cari can sayını (`Lives`), qalxanın qalan saniyəsini (`20s -> 0s`) və xal hədəfini (`Score / 1000`) müqayisə edərək riskli manevrlər (məsələn, qayanın yanındakı ürəyi götürmək) barədə qərar verir.
* **Yaratma / Strategiya Qurma (Create):** Hər yeni səviyyədə sürət və qaya sayı artdıqca oyunçu öz atəş ritmini və mövqe strategiyasını yenidən qurur.
