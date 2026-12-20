# Alien Invasion — Team 6 (Phase 2)

Python və Pygame ilə hazırlanmış **Alien Invasion** oyununun 2-ci mərhələsidir. Layihəyə tam obyekt-yönümlü (OOP) arxitektura, `unittest` avtomatlaşdırılmış testləri, vizual partlayış/qalxan effektləri və **"Cosmic Defense: UFOs, Asteroids & 10s Energy Shield"** ssenarisi əlavə olunmuşdur.

* **Layihə İdarəetmə Lövhəsi (GitHub Project Board):** [Alien Invasion Phase 2 — Team 6](https://github.com)
* **Layihə Planı:** [docs/project_plan.md](docs/project_plan.md)
* **Oyun Ssenarisi Sənədi:** [docs/scenario_document.md](docs/scenario_document.md)
* **Fəsil 11 Xülasəsi:** [docs/chapter11_summary.md](docs/chapter11_summary.md)

---

## Oyun Qaydaları və İdarəetmə

* **Hərəkət:** Sol (`←`) və Sağ (`→`) ox düymələri ilə kosmik gəmini idarə edin.
* **Atəş:** `Space` düyməsi ilə plazma lazeri atın.
* **Çıxış:** İstənilən vaxt `Q` düyməsi ilə oyundan çıxın.
* **Düşmən UFO (`+50` xal):** Lazerlə vurulduqda `50` xal qazandırır; gəmi ilə toxunduqda `-1` can azaldır.
* **Alovlu Qaya (`-1` Can):** Atəş açmaq və ya toxunmaq `-1` can itkisinə səbəb olur.
* **Kosmik Ürək (`+1` Can):** Can limitini (`3/3`-ə qədər) bərpa edir.
* **Yaşıl Pod (`10s` Qalxan):** Nadir gəlir; gəmi ətrafında **10 saniyəlik** qoruyucu enerji qalxanı aktivləşdirir.
* **Səviyyələr (`Next Level`):** 1-ci səviyyədə `1000` xala çatdıqda təbrik ekranı açılır və növbəti daha çətin səviyyəyə (`1000 -> 2000 -> 4000 -> 7000`) keçilir.

---

## Quraşdırma və İşəsalma

1. **Asılılıqları quraşdırın:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Oyunu işə salın:**
   ```bash
   python alien_invasion.py
   ```

3. **Unit testləri yoxlayın:**
   ```bash
   python -m unittest
   ```

---

## Komanda Üzvləri (Team 6)
* **Asmar Asadova** — Sistem Memarı və Layihə Lideri (`settings.py`, `alien_invasion.py`, `docs/project_plan.md`)
* **Gunay Amirahova** — Donanma və Toqquşma Mühəndisi (`alien.py`, `game_functions.py`)
* **Filiz Panahova** — UI, Statistika və Ssenari Dizayneri (`game_stats.py`, `scoreboard.py`, `button.py`, `docs/scenario_document.md`)
* **Narmin Gurbanzada** — Test və Keyfiyyət Mühəndisi (`tests/test_alien_invasion.py`, `docs/chapter11_summary.md`, `README.md`)
