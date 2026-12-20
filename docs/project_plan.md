# Oyun Ssenarisi Sənədi — "Cosmic Defense: UFOs, Asteroids & 10s Energy Shield"

**Layihə:** Alien Invasion (Mərhələ 2) — Team 6  
**Məsul Üzvlər:** Filiz Panahova (Rol 3) & Asmar Asadova (Rol 1)

---

## 1. Ssenarinin Təsviri və Məqsədi
Bu ssenari klassik *Alien Invasion* oyununa qərarvermə, resurs idarəetməsi və risk analizi mexanikaları əlavə edir. Oyunçu kosmik gəmisini idarə edərək düşmən UFO-ları məhv etməli, eyni zamanda təhlükəli alovlu qayalardan yayınmalı və faydalı kosmik kapsulları toplamalıdır.

### Oyun Qaydaları və Obyektlər
1. **Düşmən UFO (`assets/ufo.png`):** Lazerlə vurulduqda **`+50` xal** qazandırır. Gəmi ilə UFO-ya toxunmaq **`-1` Can** itkisinə səbəb olur.
2. **Alovlu Qaya / Asteroid (`assets/rock.png`):** Təhlükəli maneədir — ona atəş açmaq və ya gəmi ilə toxunmaq **`-1` Can** azaldır.
3. **Kosmik Ürək (`assets/heart.png`):** Gəmi ilə tutulduqda (və ya vurulduqda) **`+1` Can** bərpa edir (maksimum `3/3` cana qədər).
4. **Yaşıl Qalxan Kapsulu (`assets/pod.jpeg`):** Nadir hallarda peyda olur; alındıqda gəmi ətrafında **10 saniyəlik Qoruyucu Qalxan (`Shield: ON`)** aktivləşdirir. Qalxan aktiv olduqda qayaya və ya UFO-ya dəymək canı azaltmır, lakin qalxan zərbəni udaraq sönür (və ya 10 saniyə tamam olduqda avtomatik bitir).
5. **Qələbə və Növbəti Səviyyə (`Next Level`):** 1-ci səviyyədə hədəf **`1000` xal**dır. Hədəfə çatdıqda ekranda **`CONGRATULATIONS!`** mesajı və **`Next Level`** düyməsi açılır. Hər yeni səviyyədə hədəf xal artır (`1000 -> 2000 -> 4000 -> 7000`), UFO-lar sabit `50` xal verir, oyunun sürəti `10%` artır və ekrandakı qayaların sayı çoxalır.

---

## 2. Oyunçu Üçün 1 Dəqiqəlik Qısa Təlimat
* **Hərəkət:** Sol (`←`) və Sağ (`→`) ox düymələri ilə gəmini idarə edin.
* **Atəş:** `Space` düyməsi ilə yalnız **UFO-lara** atəş açın (`+50` xal).
* **Çıxış:** İstənilən vaxt **`Q`** düyməsi ilə oyundan çıxın.
* **Diqqət:** **Alovlu qayalara** atəş açmayın və onlardan yayının (`-1` can).
* **Bonuslar:** **Ürəkləri** toplayaraq canınızı artırın, **Yaşıl Podları** tutaraq 10 saniyəlik qoruyucu qalxan qazanın.

---

## 3. Pedaqoji Əsaslandırma (Bloom Taksonomiyası)
* **Təhlil Etmə (Analyze):** Oyunçu ekrana düşən 4 fərqli obyekti (UFO, Qaya, Ürək, Pod) saniyələr içində vizual olaraq fərqləndirir və hansına atəş açıb, hansından yayınmalı olduğunu analiz edir.
* **Qiymətləndirmə (Evaluate):** Oyunçu cari can sayını (`Lives`), qalxanın qalan saniyəsini (`10s -> 0s`) və xal hədəfini (`Score / Target`) müqayisə edərək riskli manevrlər barədə qərar verir.
* **Strategiya Qurma (Create):** Hər yeni səviyyədə sürət və qaya sayı artdıqca oyunçu öz atəş ritmini və mövqe strategiyasını yenidən qurur.
