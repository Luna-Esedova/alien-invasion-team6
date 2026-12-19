# Layihə İdarəetmə Planı — Alien Invasion (Mərhələ 2)

**Komanda:** Team 6 (`alien-invasion-team6`)  
**Son Təhvil Tarixi:** 20 Dekabr 2026, 23:59  
**Layihə İdarəetmə Lövhəsi:** [GitHub Project Board — Alien Invasion Phase 2](https://github.com/users/Luna-Esedova/projects/2)

---

## 1. Komanda Tərkibi və Vəzifə Bölgüsü

Paralel işləmək və kod toqquşmalarının (merge conflicts) qarşısını almaq üçün komanda üzvləri arasında modullar və sənədlər üzrə aşağıdakı kimi dəqiq məsuliyyət bölgüsü aparılmışdır:

| Komanda Üzvü | Rol | Cavabdeh Olduğu Fayllar | Əsas Vəzifə və Məsuliyyətlər |
| :--- | :--- | :--- | :--- |
| **Asmar Asadova** | 1. Sistem Memarı və Layihə Lideri | `settings.py`<br>`alien_invasion.py`<br>`docs/project_plan.md` | GitHub Project Board-un qurulması, iş qrafiki və resurs planının hazırlanması, Fəsil 13–14 parametrlərinin (`increase_speed()`) və əsas oyun dövrəsinin inteqrasiyası. |
| **Gunay Amirahova** | 2. Donanma və Toqquşma Mühəndisi | `alien.py`<br>`game_functions.py` | `Alien` sinfinin (`check_edges()`, `update()`) və yadplanetli donanması şəbəkəsinin yaradılması; güllə-yadplanetli və yadplanetli-gəmi toqquşmalarının kodlaşdırılması. |
| **Filiz Panahova** | 3. UI, Statistika və Ssenari Dizayneri | `game_stats.py`<br>`scoreboard.py`<br>`button.py`<br>`docs/scenario_document.md` | `GameStats`, `Scoreboard` və `Button` siniflərinin qurulması; Bloom Taksonomiyasına uyğun orijinal oyun ssenarisinin kodlaşdırılması və ssenari sənədinin yazılması. |
| **Narmin Gurbanzada** | 4. Test və Keyfiyyət Mühəndisi (QA) | `tests/test_alien_invasion.py`<br>`docs/chapter11_summary.md`<br>`README.md` | Fəsil 11 xülasəsinin hazırlanması, `unittest` ilə avtomatlaşdırılmış testlərin yazılması, Pull Request-lərin yoxlanılması və `README.md` sənədləşməsi. |

---

## 2. Resurs Planı

### 2.1. İnsan Resursları və İş Yükü Bölgüsü
Layihənin 20 Dekabr 2026 tarixinədək keyfiyyətlə tamamlanması üçün hər bir komanda üzvünün həftəlik orta iş yükü **5–6 saat** (ümumi layihə boyunca təxminən **18–20 saat / nəfər**) olaraq planlaşdırılmışdır:

* **Asmar Asadova (Həftəlik 6 saat):** Memarlıq qərarları, vaxt bölgüsünə nəzarət, `Settings` və əsas dövrənin koordinasiyası.
* **Gunay Amirahova (Həftəlik 5–6 saat):** Oyun fizikası, donanma alqoritmləri və toqquşma məntiqinin yazılması.
* **Filiz Panahova (Həftəlik 6 saat):** İstifadəçi interfeysi (HUD), pedaqoji ssenari dizaynı və sənədləşdirilməsi.
* **Narmin Gurbanzada (Həftəlik 5 saat):** Kod keyfiyyətinə nəzarət (QA), unit testlərin yazılması və sənədlərin yekun auditi.

### 2.2. Texniki Resurslar və Alətlər
* **Proqramlaşdırma Dili və Kitabxana:** Python 3.10+, Pygame (`pygame>=2.5.0`), standart `unittest` modulu.
* **Versiya Nəzarəti:** Git və GitHub Desktop (hər üzv üçün ayrıca `feature-*` budağı və Pull Request iş axını).
* **Layihə İdarəetmə Aləti:** GitHub Projects (Kanban lövhəsi: *Backlog, To Do, In Progress, Review, Done*).
* **Kod Redaktoru:** Visual Studio Code.

---

## 3. Ara Mərhələlər (Milestones) və İş Qrafiki

| Ara Mərhələ | Daxili Son Tarix | Məsul Üzv(lər) | Təxmini Əmək Sərfi | Gözlənilən Nəticə (Deliverable) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Planlama və Fəsil 11 Testləri** | 11 Dekabr 2026 | Asmar Asadova<br>Narmin Gurbanzada | 4 saat / nəfər | GitHub Project Board, `docs/project_plan.md`, `docs/chapter11_summary.md` və ilkin test strukturu. |
| **2. Fəsil 13–14 Əsas Mexanikaları** | 15 Dekabr 2026 | Asmar Asadova<br>Gunay Amirahova<br>Filiz Panahova | 6 saat / nəfər | Tam işlək yadplanetli donanması, toqquşmalar, can limiti, Play düyməsi və `Scoreboard`. |
| **3. Orijinal Ssenari və Testlərin Tamamlanması** | 18 Dekabr 2026 | Filiz Panahova<br>Narmin Gurbanzada | 6 saat / nəfər | Bloom Taksonomiyasına əsaslanan xüsusi oyun ssenarisi, `docs/scenario_document.md` və bütün `unittest` testləri. |
| **4. Yekun İnteqrasiya, Audit və Təhvil** | 19–20 Dekabr 2026 | Bütün Komanda | 3 saat / nəfər | Bütün budaqların `main`-ə birləşdirilməsi, `python -m unittest` (OK), `README.md` yenilənməsi və Blackboard təhvili. |
