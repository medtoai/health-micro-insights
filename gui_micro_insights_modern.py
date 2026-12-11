# gui_micro_insights.py
import tkinter as tk
from tkinter import ttk, messagebox

# Modüllerinizden mevcut mantığı içe aktarıyoruz
from bmi_core import analyze_bmi
from sleep_insight_cli import analyze_sleep
from water_intake_cli import analyze_water_intake

TRANSLATIONS = {
    "TR": {
        "win_title": "Sağlık Analizi & Büyüme Takibi (WHO Tabanlı)",
        "header": "Klinik Sağlık Analizörü",
        "sub": "Sadece bilgilendirme amaçlıdır — tıbbi tavsiye yerine geçmez.",
        "tab_bmi": "VKİ & Büyüme",
        "tab_sleep": "Uyku Değerlendirmesi",
        "tab_water": "Su Tüketimi",
        "footer": "İpucu: Ondalıklar için nokta veya virgül kullanabilirsiniz (ör. 70.5 veya 70,5).",
        "lbl_inputs": "Girdi Parametreleri",
        "lbl_result": "Analiz Sonucu",
        "lbl_height": "Boy (cm):",
        "lbl_weight": "Kilo (kg):",
        "lbl_sleep_hours": "Uyku Süresi (Saat):",
        "btn_calc": "Hesapla",
        "btn_clear": "Temizle",
        "btn_analyze": "Analiz Et",
        "btn_estimate": "Hesapla",
        "err_title": "Hata",
        "field_height": "Boy",
        "field_weight": "Kilo",
        "field_sleep": "Uyku süresi",
        "err_empty": "boş bırakılamaz.",
        "err_number": "geçerli bir sayı olmalıdır.",
        "res_bmi": "VKİ",
        "res_category": "Kategori (WHO)",
        "res_interpretation": "Açıklama",
        "res_healthy_range": "Sağlıklı kilo aralığı (VKİ 18.5–24.9)",
        "res_sleep": "Uyku",
        "res_hours_unit": "saat",
        "res_summary": "Özet",
        "res_tips": "Tavsiyeler",
        "res_water_need": "Tahmini günlük su ihtiyacı",
        # VKİ Çevirileri
        "cat_underweight": "Zayıf",
        "cat_normal": "Normal Kilo",
        "cat_overweight": "Fazla Kilolu",
        "cat_obese_1": "1. Derece Obezite",
        "cat_obese_2": "2. Derece Obezite",
        "cat_obese_3": "3. Derece (Morbid) Obezite",
        "interp_underweight": "VKİ WHO sağlıklı aralığının altındadır.",
        "interp_normal": "VKİ WHO sağlıklı aralığındadır.",
        "interp_overweight": "VKİ WHO sağlıklı aralığının üzerindedir.",
        "interp_obese": "VKİ obezite kategorisindedir.",
        # Uyku Çevirileri
        "sleep_cat_recommended": "Önerilen Aralıkta",
        "sleep_cat_short": "Kısa Uyku",
        "sleep_cat_long": "Uzun Uyku",
        "sleep_msg_recommended": "Harika — Bu süre yetişkinler için genel olarak önerilen uyku aralığındadır (7-9 saat).",
        "sleep_msg_short": "Uyku süreniz yetişkinler için önerilen 7–9 saatin altındadır.",
        "sleep_msg_long": "Uyku süreniz yetişkinler için önerilen 7–9 saatin üzerindedir.",
        "sleep_tip_schedule": "Hafta sonları da dahil olmak üzere uyku saatinizi düzenli tutun.",
        "sleep_tip_daylight": "Mümkünse sabahları gün ışığı alın.",
        "sleep_tip_tired": "Hâlâ yorgun hissediyorsanız, uyku kalitenizi takip edin (horlama, uyanmalar, stres).",
        "sleep_tip_earlier": "Yatma saatinizi birkaç gece için 15–30 dakika öne çekin.",
        "sleep_tip_environment": "Yatak odasını serin, karanlık ve sessiz tutun.",
        "sleep_tip_meals": "Sık sık uyanıyorsanız, gece geç saatlerde ağır yemek yemekten kaçının.",
        # Su Çevirileri
        "water_msg_template": "Tahmini günlük su ihtiyacınız yaklaşık {liters} litredir. Bu genel bir kılavuzdur; aktivite, iklim ve sağlık durumuna göre değişebilir.",
        "water_tip_even": "Su tüketimini gün içine eşit şekilde yayın.",
        "water_tip_exercise": "Egzersiz yaparken veya sıcak havalarda su alımını artırın.",
        "water_tip_urine": "İdrar renginizi kontrol edin: açık sarı renk genellikle yeterli hidrasyonu gösterir."
    },
    "EN": {
        "win_title": "Health Micro-Insights (WHO-based)",
        "header": "Health Micro-Insights",
        "sub": "Educational only — not medical advice",
        "tab_bmi": "BMI Analysis",
        "tab_sleep": "Sleep Assessment",
        "tab_water": "Water Intake",
        "footer": "Tip: Use dot or comma for decimals (e.g., 70.5 or 70,5).",
        "lbl_inputs": "Inputs",
        "lbl_result": "Result",
        "lbl_height": "Height (cm):",
        "lbl_weight": "Weight (kg):",
        "lbl_sleep_hours": "Sleep hours (last night):",
        "btn_calc": "Calculate",
        "btn_clear": "Clear",
        "btn_analyze": "Analyze",
        "btn_estimate": "Estimate",
        "err_title": "Error",
        "field_height": "Height",
        "field_weight": "Weight",
        "field_sleep": "Sleep hours",
        "err_empty": "cannot be empty.",
        "err_number": "must be a valid number.",
        "res_bmi": "BMI",
        "res_category": "Category (WHO)",
        "res_interpretation": "Interpretation",
        "res_healthy_range": "Healthy weight range (BMI 18.5–24.9)",
        "res_sleep": "Sleep",
        "res_hours_unit": "hours",
        "res_summary": "Summary",
        "res_tips": "Quick tips",
        "res_water_need": "Estimated daily water need",
        "cat_underweight": "Underweight",
        "cat_normal": "Normal weight",
        "cat_overweight": "Overweight",
        "cat_obese_1": "Obesity Class I",
        "cat_obese_2": "Obesity Class II",
        "cat_obese_3": "Obesity Class III",
        "interp_underweight": "BMI is below the WHO healthy range.",
        "interp_normal": "BMI is within the WHO healthy range.",
        "interp_overweight": "BMI is above the WHO healthy range.",
        "interp_obese": "BMI is in the obese range.",
        "sleep_cat_recommended": "Recommended Range",
        "sleep_cat_short": "Short Sleep",
        "sleep_cat_long": "Long Sleep",
        "sleep_msg_recommended": "Great — this is within the commonly recommended adult sleep range (often 7–9 hours).",
        "sleep_msg_short": "Sleep duration is below the recommended 7–9 hours for adults.",
        "sleep_msg_long": "Sleep duration is above the recommended 7–9 hours for adults.",
        "sleep_tip_schedule": "Keep your schedule consistent even on weekends.",
        "sleep_tip_daylight": "Get daylight exposure in the morning if possible.",
        "sleep_tip_tired": "If you still feel tired, track quality (snoring, awakenings, stress).",
        "sleep_tip_earlier": "Shift bedtime earlier by 15–30 minutes for a few nights.",
        "sleep_tip_environment": "Keep the bedroom cool, dark, and quiet.",
        "sleep_tip_meals": "If you wake up often, avoid heavy meals late at night.",
        "water_msg_template": "Estimated daily water need is about {liters} liters. This is a general guideline and may vary with activity, climate, and health.",
        "water_tip_even": "Spread water intake evenly throughout the day.",
        "water_tip_exercise": "Increase intake during exercise or hot weather.",
        "water_tip_urine": "Check urine color: pale yellow usually indicates adequate hydration."
    },
    "FI": {
        "win_title": "Terveys- ja Kasvuanalyysi (WHO)",
        "header": "Terveys- ja Kasvuarviointi",
        "sub": "Vain tiedoksi — ei korvaa lääketieteellistä neuvoa",
        "tab_bmi": "BMI-analyysi",
        "tab_sleep": "Uniarviointi",
        "tab_water": "Vedentarve",
        "footer": "Vinkki: Voit käyttää desimaaleissa pistettä tai pilkkua (esim. 70.5 tai 70,5).",
        "lbl_inputs": "Syötteet",
        "lbl_result": "Tulos",
        "lbl_height": "Pituus (cm):",
        "lbl_weight": "Paino (kg):",
        "lbl_sleep_hours": "Uniaika (tuntia):",
        "btn_calc": "Laske",
        "btn_clear": "Tyhjennä",
        "btn_analyze": "Analysoi",
        "btn_estimate": "Arvioi",
        "err_title": "Virhe",
        "field_height": "Pituus",
        "field_weight": "Paino",
        "field_sleep": "Uniaika",
        "err_empty": "ei voi olla tyhjä.",
        "err_number": "täytyy olla kelvollinen luku.",
        "res_bmi": "BMI",
        "res_category": "Luokitus (WHO)",
        "res_interpretation": "Tulkinta",
        "res_healthy_range": "Terveellinen painoalue (BMI 18.5–24.9)",
        "res_sleep": "Uni",
        "res_hours_unit": "tuntia",
        "res_summary": "Yhteenveto",
        "res_tips": "Vinkit",
        "res_water_need": "Arvioitu päivittäinen vedentarve",
        "cat_underweight": "Alipaino",
        "cat_normal": "Normaali paino",
        "cat_overweight": "Ylipaino",
        "cat_obese_1": "Lihavuus (Luokka I)",
        "cat_obese_2": "Lihavuus (Luokka II)",
        "cat_obese_3": "Vaikea lihavuus (Luokka III)",
        "interp_underweight": "BMI on WHO:n terveen alueen alapuolella.",
        "interp_normal": "BMI on WHO:n terveellä alueella.",
        "interp_overweight": "BMI on WHO:n terveen alueen yläpuolella.",
        "interp_obese": "BMI on lihavuusalueella.",
        "sleep_cat_recommended": "Suositellulla alueella",
        "sleep_cat_short": "Liian vähäinen uni",
        "sleep_cat_long": "Runsas uni",
        "sleep_msg_recommended": "Hienoa — tämä on aikuisille yleisesti suositellulla unialueella (7–9 tuntia).",
        "sleep_msg_short": "Uniaikasi on alle aikuisille suositellun 7–9 tunnin.",
        "sleep_msg_long": "Uniaikasi on yli aikuisille suositellun 7–9 tunnin.",
        "sleep_tip_schedule": "Pidä uniarytmi säännöllisenä myös viikonloppuisin.",
        "sleep_tip_daylight": "Hanki päivänvaloa aamuisin, jos mahdollista.",
        "sleep_tip_tired": "Jos tunnet silti itsesi väsyneeksi, seuraa unen laatua (kuorsaus, heräilyt, stressi).",
        "sleep_tip_earlier": "Aikaista nukkumaanmenoa 15–30 minuuttia muutaman yön ajan.",
        "sleep_tip_environment": "Pidä makuuhuone viileänä, pimeänä ja hiljaisena.",
        "sleep_tip_meals": "Jos heräilet usein, vältä raskaita aterioita myöhään illalla.",
        "water_msg_template": "Arvioitu päivittäinen vedentarve on noin {liters} litraa. Tämä on yleinen ohje ja voi vaihdella aktiivisuuden, ilmaston ja terveyden mukaan.",
        "water_tip_even": "Jaa vedenjuonti tasaisesti pitkin päivää.",
        "water_tip_exercise": "Lisää vedenjuontia liikunnan tai kuuman sään aikana.",
        "water_tip_urine": "Tarkista virtsan väri: vaaleankeltainen kertoo yleensä riittävästä nesteytyksestä."
    }
}


# --- Yardımcı Çeviri Fonksiyonları ---
def _normalize_text(value: str) -> str:
    """Normalize text for language-independent keyword matching."""
    return " ".join(str(value).strip().lower().split())


def translate_bmi_category(category_str: str, lang: str) -> str:
    """Translate BMI category labels returned by any of the core modules."""
    t = TRANSLATIONS.get(lang, TRANSLATIONS["TR"])
    cat = _normalize_text(category_str)

    # Underweight / alipaino / zayıf
    if any(key in cat for key in (
        "underweight", "alipaino", "alipainoinen", "zayıf", "zayif"
    )):
        return t["cat_underweight"]

    # Normal weight / normaali paino / normal kilo
    if any(key in cat for key in (
        "normal weight", "normal weight", "normaali paino",
        "normal paino", "normal kilo"
    )) or cat in ("normal", "normaali"):
        return t["cat_normal"]

    # Overweight / ylipaino / fazla kilolu
    if any(key in cat for key in (
        "overweight", "ylipaino", "ylipainoinen",
        "fazla kilolu", "fazla kilo"
    )):
        return t["cat_overweight"]

    # Obesity classes. Check the highest class first.
    if any(key in cat for key in (
        "class iii", "class 3", "luokka iii", "luokka 3",
        "3. derece", "3. derece obezite", "3 derece"
    )):
        return t["cat_obese_3"]

    if any(key in cat for key in (
        "class ii", "class 2", "luokka ii", "luokka 2",
        "2. derece", "2. derece obezite", "2 derece"
    )):
        return t["cat_obese_2"]

    if any(key in cat for key in (
        "class i", "class 1", "luokka i", "luokka 1",
        "1. derece", "1. derece obezite", "1 derece"
    )):
        return t["cat_obese_1"]

    if any(key in cat for key in (
        "obese", "obesity", "lihavuus", "lihava", "obezite"
    )):
        return t["cat_obese_1"]

    # The core modules should normally return one of the known categories.
    # If they do not, do not leak another language into the UI.
    return t["cat_normal"]


def translate_bmi_interp(interp_str: str, lang: str) -> str:
    """Translate BMI interpretation text returned by any core module."""
    t = TRANSLATIONS.get(lang, TRANSLATIONS["TR"])
    inp = _normalize_text(interp_str)

    if any(key in inp for key in (
        "below", "under", "below the", "alipaino", "alipainon",
        "altında", "altinda", "alle", "terveen alueen alapuolella"
    )):
        return t["interp_underweight"]

    if any(key in inp for key in (
        "within", "normal", "healthy range", "terveellä alueella",
        "terveella alueella", "healthy", "sağlıklı aralığında",
        "saglikli araliginda"
    )):
        return t["interp_normal"]

    if any(key in inp for key in (
        "above", "overweight", "yläpuolella", "ylapuolella",
        "ylipaino", "üzerindedir", "uzerindedir"
    )):
        return t["interp_overweight"]

    if any(key in inp for key in (
        "obese", "obesity", "lihavuus", "lihavuusalueella", "obezite"
    )):
        return t["interp_obese"]

    # Do not show an untranslated core-module sentence.
    return t["interp_obese"]


def translate_sleep_data(
    category_str: str,
    message_str: str,
    raw_tips: list,
    lang: str,
    hours: float = None
):
    """Return completely localized sleep category, message and tips."""
    t = TRANSLATIONS.get(lang, TRANSLATIONS["TR"])
    cat_lower = _normalize_text(category_str)
    msg_lower = _normalize_text(message_str)

    # Prefer the numeric value because it is language-independent.
    if hours is not None and hours < 7:
        cat = t["sleep_cat_short"]
        msg = t["sleep_msg_short"]
    elif hours is not None and hours > 9:
        cat = t["sleep_cat_long"]
        msg = t["sleep_msg_long"]
    elif any(key in cat_lower or key in msg_lower for key in (
        "short", "deprived", "insufficient",
        "lyhyt", "vähäinen", "vahainen", "univaje",
        "kısa uyku", "kisa uyku"
    )):
        cat = t["sleep_cat_short"]
        msg = t["sleep_msg_short"]
    elif any(key in cat_lower or key in msg_lower for key in (
        "long", "excessive",
        "pitkä", "pitka", "runsas uni",
        "uzun uyku"
    )):
        cat = t["sleep_cat_long"]
        msg = t["sleep_msg_long"]
    else:
        cat = t["sleep_cat_recommended"]
        msg = t["sleep_msg_recommended"]

    translated_tips = []
    for tip in raw_tips or []:
        tip_l = _normalize_text(tip)

        if any(key in tip_l for key in (
            "schedule", "consistent", "routine", "regular",
            "säännöll", "saannoll", "uniarytmi", "regel",
            "düzenli", "duzenli", "uyku saati"
        )):
            translated_tips.append(t["sleep_tip_schedule"])

        elif any(key in tip_l for key in (
            "daylight", "morning", "sunlight",
            "päivänval", "paivanval", "aamu", "dagsljus",
            "gün ışığı", "gun isigi", "sabah"
        )):
            translated_tips.append(t["sleep_tip_daylight"])

        elif any(key in tip_l for key in (
            "tired", "snoring", "awaken", "stress",
            "väsym", "vasym", "kuors", "heräil", "heraile",
            "yorgun", "yorgun", "horlama", "uyanma", "stres"
        )):
            translated_tips.append(t["sleep_tip_tired"])

        elif any(key in tip_l for key in (
            "earlier", "bedtime", "go to bed",
            "aikaista", "nukkumaanmeno",
            "yatma", "yatma saati", "erken"
        )):
            translated_tips.append(t["sleep_tip_earlier"])

        elif any(key in tip_l for key in (
            "cool", "dark", "quiet", "bedroom",
            "viile", "pime", "hilj", "makuuhuone",
            "serin", "karanlık", "karanlik", "sessiz", "yatak odası"
        )):
            translated_tips.append(t["sleep_tip_environment"])

        elif any(key in tip_l for key in (
            "wake up", "waking", "meals", "heavy", "late at night",
            "heräil", "herail", "ater", "myöhään", "myohaan",
            "uyan", "öğün", "ogun", "geç saat", "gec saat"
        )):
            translated_tips.append(t["sleep_tip_meals"])

        else:
            # Do not leak an untranslated tip from a core module.
            translated_tips.append(t["sleep_tip_schedule"])

    return cat, msg, translated_tips


def translate_water_data(liters: str, raw_tips: list, lang: str):
    """Return completely localized water message and tips."""
    t = TRANSLATIONS.get(lang, TRANSLATIONS["TR"])
    msg = t["water_msg_template"].format(liters=liters)

    translated_tips = []
    for tip in raw_tips or []:
        tip_l = _normalize_text(tip)

        if any(key in tip_l for key in (
            "evenly", "throughout", "spread", "regular",
            "tasaisesti", "pitkin päivää", "pitkin paivaa",
            "eşit", "esit", "gün içine", "gun icine"
        )):
            translated_tips.append(t["water_tip_even"])

        elif any(key in tip_l for key in (
            "exercise", "hot", "heat", "activity",
            "liikunta", "kuuma", "aktiivisuus",
            "egzersiz", "sıcak", "sicak", "aktivite"
        )):
            translated_tips.append(t["water_tip_exercise"])

        elif any(key in tip_l for key in (
            "urine", "color", "colour", "hydration",
            "virtsa", "väri", "vari", "nesteytys",
            "idrar", "renk", "hidrasyon"
        )):
            translated_tips.append(t["water_tip_urine"])

        else:
            # Do not leak an untranslated tip from a core module.
            translated_tips.append(t["water_tip_even"])

    return msg, translated_tips


def parse_float(value: str, field_key: str, lang: str = "TR") -> float:
    t = TRANSLATIONS.get(lang, TRANSLATIONS["TR"])
    field_name = t.get(field_key, field_key)
    value = value.strip().replace(",", ".")
    if not value:
        raise ValueError(f"{field_name} {t['err_empty']}")
    try:
        return float(value)
    except ValueError:
        raise ValueError(f"{field_name} {t['err_number']}")


def translate_error(error: Exception, lang: str) -> str:
    """Keep runtime errors shown to the user in the selected language."""
    t = TRANSLATIONS.get(lang, TRANSLATIONS["TR"])
    error_text = _normalize_text(error)

    # Preserve the useful field-validation messages generated by parse_float.
    for field_key in ("field_height", "field_weight", "field_sleep"):
        field_name = _normalize_text(t[field_key])
        if field_name in error_text:
            if "empty" in error_text or "tyhjä" in error_text or "boş" in error_text or "bos" in error_text:
                return f"{t[field_key]} {t['err_empty']}"
            if "valid number" in error_text or "kelvollinen luku" in error_text or "geçerli" in error_text or "gecerli" in error_text:
                return f"{t[field_key]} {t['err_number']}"

    # Core-module errors may be written in another language.
    # A localized generic message prevents language leakage in the GUI.
    return {
        "TR": "İşlem sırasında bir hata oluştu. Lütfen girdi değerlerini kontrol edin.",
        "EN": "An error occurred while processing the input. Please check the entered values.",
        "FI": "Syötteen käsittelyssä tapahtui virhe. Tarkista syötetyt arvot."
    }.get(lang, "An error occurred while processing the input.")



class MicroInsightsApp(tk.Tk):
    """Modern, dependency-free Tkinter interface for the health micro-insights app."""

    BG = "#F4F7FB"
    CARD = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#667085"
    PRIMARY = "#2563EB"
    PRIMARY_DARK = "#1D4ED8"
    BORDER = "#D9E1EC"
    SUCCESS = "#15803D"

    def __init__(self):
        super().__init__()

        self.current_lang = "TR"
        self.geometry("920x680")
        self.minsize(860, 620)
        self.configure(bg=self.BG)

        self._setup_style()
        self._build_shell()
        self._build_bmi_tab()
        self._build_sleep_tab()
        self._build_water_tab()
        self._update_ui_language()

    # ---------------- Appearance ----------------
    def _setup_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "App.TFrame",
            background=self.BG
        )
        style.configure(
            "Card.TFrame",
            background=self.CARD,
            relief="flat"
        )
        style.configure(
            "Title.TLabel",
            background=self.BG,
            foreground=self.TEXT,
            font=("Segoe UI", 22, "bold")
        )
        style.configure(
            "Subtitle.TLabel",
            background=self.BG,
            foreground=self.MUTED,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Section.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 12, "bold")
        )
        style.configure(
            "Body.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Muted.TLabel",
            background=self.CARD,
            foreground=self.MUTED,
            font=("Segoe UI", 9)
        )
        style.configure(
            "Value.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 26, "bold")
        )
        style.configure(
            "Result.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(18, 10),
            background=self.PRIMARY,
            foreground="white",
            borderwidth=0
        )
        style.map(
            "Primary.TButton",
            background=[("active", self.PRIMARY_DARK), ("pressed", self.PRIMARY_DARK)],
            foreground=[("active", "white"), ("pressed", "white")]
        )
        style.configure(
            "Secondary.TButton",
            font=("Segoe UI", 10),
            padding=(16, 10),
            background="#E9EEF7",
            foreground=self.TEXT,
            borderwidth=0
        )
        style.map(
            "Secondary.TButton",
            background=[("active", "#DDE5F2"), ("pressed", "#DDE5F2")]
        )
        style.configure(
            "Modern.TEntry",
            padding=9,
            fieldbackground="white",
            foreground=self.TEXT,
            bordercolor=self.BORDER,
            lightcolor=self.BORDER,
            darkcolor=self.BORDER
        )
        style.configure(
            "Modern.TCombobox",
            padding=7,
            fieldbackground="white",
            foreground=self.TEXT
        )
        style.configure(
            "Modern.TNotebook",
            background=self.BG,
            borderwidth=0,
            tabmargins=(0, 0, 0, 0)
        )
        style.configure(
            "Modern.TNotebook.Tab",
            padding=(20, 11),
            background="#E9EEF7",
            foreground=self.MUTED,
            font=("Segoe UI", 10, "bold"),
            borderwidth=0
        )
        style.map(
            "Modern.TNotebook.Tab",
            background=[("selected", self.CARD)],
            foreground=[("selected", self.PRIMARY)]
        )

    def _card(self, parent, **kwargs):
        frame = tk.Frame(
            parent,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1,
            bd=0,
            **kwargs
        )
        return frame

    def _build_shell(self):
        root = tk.Frame(self, bg=self.BG)
        root.pack(fill="both", expand=True, padx=28, pady=24)

        top = tk.Frame(root, bg=self.BG)
        top.pack(fill="x", pady=(0, 18))

        title_area = tk.Frame(top, bg=self.BG)
        title_area.pack(side="left", fill="x", expand=True)

        self.header = ttk.Label(title_area, style="Title.TLabel")
        self.header.pack(anchor="w")

        self.sub = ttk.Label(title_area, style="Subtitle.TLabel")
        self.sub.pack(anchor="w", pady=(5, 0))

        language_area = tk.Frame(top, bg=self.BG)
        language_area.pack(side="right", anchor="n")

        self.lang_var = tk.StringVar(value="TR")
        self.lang_combo = ttk.Combobox(
            language_area,
            textvariable=self.lang_var,
            values=["TR", "EN", "FI"],
            state="readonly",
            width=7,
            style="Modern.TCombobox"
        )
        self.lang_combo.pack()
        self.lang_combo.bind("<<ComboboxSelected>>", self._on_language_change)

        self.notebook = ttk.Notebook(
            root,
            style="Modern.TNotebook"
        )
        self.notebook.pack(fill="both", expand=True)

        footer = tk.Frame(root, bg=self.BG)
        footer.pack(fill="x", pady=(12, 0))

        self.footer = ttk.Label(footer, style="Subtitle.TLabel")
        self.footer.pack(side="left")

        self.version = ttk.Label(
            footer,
            text="Micro-Insights • Desktop",
            style="Subtitle.TLabel"
        )
        self.version.pack(side="right")

    def _make_tab(self):
        tab = tk.Frame(self.notebook, bg=self.BG)
        return tab

    def _build_input_card(self, parent, title):
        card = self._card(parent)
        card.pack(fill="x", pady=(0, 14))

        title_label = ttk.Label(card, text=title, style="Section.TLabel")
        title_label.pack(anchor="w", padx=20, pady=(18, 12))

        body = tk.Frame(card, bg=self.CARD)
        body.pack(fill="x", padx=20, pady=(0, 18))

        return card, body

    def _build_action_row(self, parent):
        row = tk.Frame(parent, bg=self.BG)
        row.pack(fill="x", pady=(0, 14))
        return row

    def _build_result_card(self, parent, title):
        card = self._card(parent)
        card.pack(fill="both", expand=True)

        title_label = ttk.Label(card, text=title, style="Section.TLabel")
        title_label.pack(anchor="w", padx=20, pady=(18, 8))

        return card

    def _set_text(self, widget, text):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.configure(state="disabled")

    def _make_result_text(self, parent, height=9):
        text = tk.Text(
            parent,
            height=height,
            wrap="word",
            bg=self.CARD,
            fg=self.TEXT,
            insertbackground=self.TEXT,
            selectbackground="#DCE8FF",
            selectforeground=self.TEXT,
            relief="flat",
            bd=0,
            highlightthickness=0,
            font=("Segoe UI", 10),
            padx=20,
            pady=12
        )
        text.pack(fill="both", expand=True, padx=0, pady=(0, 12))
        text.configure(state="disabled")
        return text

    # ---------------- Language ----------------
    def _on_language_change(self, event=None):
        self.current_lang = self.lang_var.get()
        self._update_ui_language()

    def _update_ui_language(self):
        t = TRANSLATIONS.get(self.current_lang, TRANSLATIONS["TR"])

        self.title(t.get("win_title", "Health Micro-Insights"))
        self.header.config(text=t.get("header", "Health Micro-Insights"))
        self.sub.config(text=t.get("sub", ""))
        self.footer.config(text=t.get("footer", ""))

        self.notebook.tab(0, text=f"  {t.get('tab_bmi', 'BMI')}  ")
        self.notebook.tab(1, text=f"  {t.get('tab_sleep', 'Sleep')}  ")
        self.notebook.tab(2, text=f"  {t.get('tab_water', 'Water')}  ")

        self.bmi_inputs_title.config(text=t["lbl_inputs"])
        self.bmi_results_title.config(text=t["lbl_result"])
        self.lbl_bmi_height.config(text=t["lbl_height"])
        self.lbl_bmi_weight.config(text=t["lbl_weight"])
        self.btn_bmi_calc.config(text=t["btn_calc"])
        self.btn_bmi_clear.config(text=t["btn_clear"])

        self.sleep_inputs_title.config(text=t["lbl_inputs"])
        self.sleep_results_title.config(text=t["lbl_result"])
        self.lbl_sleep_hours.config(text=t["lbl_sleep_hours"])
        self.btn_sleep_analyze.config(text=t["btn_analyze"])
        self.btn_sleep_clear.config(text=t["btn_clear"])

        self.water_inputs_title.config(text=t["lbl_inputs"])
        self.water_results_title.config(text=t["lbl_result"])
        self.lbl_water_weight.config(text=t["lbl_weight"])
        self.btn_water_estimate.config(text=t["btn_estimate"])
        self.btn_water_clear.config(text=t["btn_clear"])

    # ---------------- BMI ----------------
    def _build_bmi_tab(self):
        tab = self._make_tab()
        self.notebook.add(tab, text="  BMI  ")

        content = tk.Frame(tab, bg=self.BG)
        content.pack(fill="both", expand=True, padx=16, pady=16)

        self.bmi_input_card = self._card(content)
        self.bmi_input_card.pack(fill="x", pady=(0, 14))

        self.bmi_inputs_title = ttk.Label(
            self.bmi_input_card, style="Section.TLabel"
        )
        self.bmi_inputs_title.pack(anchor="w", padx=20, pady=(18, 12))

        form = tk.Frame(self.bmi_input_card, bg=self.CARD)
        form.pack(fill="x", padx=20, pady=(0, 18))
        form.grid_columnconfigure(1, weight=1)
        form.grid_columnconfigure(3, weight=1)

        self.lbl_bmi_height = ttk.Label(form, style="Body.TLabel")
        self.lbl_bmi_height.grid(row=0, column=0, sticky="w", padx=(0, 10))

        self.bmi_height = ttk.Entry(form, width=18, style="Modern.TEntry")
        self.bmi_height.grid(row=0, column=1, sticky="ew", padx=(0, 24))

        self.lbl_bmi_weight = ttk.Label(form, style="Body.TLabel")
        self.lbl_bmi_weight.grid(row=0, column=2, sticky="w", padx=(0, 10))

        self.bmi_weight = ttk.Entry(form, width=18, style="Modern.TEntry")
        self.bmi_weight.grid(row=0, column=3, sticky="ew")

        actions = self._build_action_row(content)

        self.btn_bmi_calc = ttk.Button(
            actions,
            style="Primary.TButton",
            command=self._on_bmi_calculate
        )
        self.btn_bmi_calc.pack(side="left")

        self.btn_bmi_clear = ttk.Button(
            actions,
            style="Secondary.TButton",
            command=self._on_bmi_clear
        )
        self.btn_bmi_clear.pack(side="left", padx=10)

        result_card = self._card(content)
        result_card.pack(fill="both", expand=True)

        self.bmi_results_title = ttk.Label(
            result_card, style="Section.TLabel"
        )
        self.bmi_results_title.pack(anchor="w", padx=20, pady=(18, 4))

        self.bmi_result = self._make_result_text(result_card, height=9)

    def _on_bmi_calculate(self):
        t = TRANSLATIONS.get(self.current_lang, TRANSLATIONS["TR"])

        try:
            h = parse_float(
                self.bmi_height.get(),
                "field_height",
                self.current_lang
            )
            w = parse_float(
                self.bmi_weight.get(),
                "field_weight",
                self.current_lang
            )

            result = analyze_bmi(weight_kg=w, height_cm=h)

            cat_translated = translate_bmi_category(
                str(result.category),
                self.current_lang
            )
            interp_translated = translate_bmi_interp(
                str(result.interpretation),
                self.current_lang
            )

            text = (
                f"{t['res_bmi']}: {result.bmi}\n"
                f"{t['res_category']}: {cat_translated}\n"
                f"{t['res_interpretation']}: {interp_translated}\n\n"
                f"{t['res_healthy_range']}: "
                f"{result.healthy_weight_min}–"
                f"{result.healthy_weight_max} kg\n"
            )

            self._set_text(self.bmi_result, text)

        except Exception as e:
            messagebox.showerror(
                t["err_title"],
                translate_error(e, self.current_lang)
            )

    def _on_bmi_clear(self):
        self.bmi_height.delete(0, "end")
        self.bmi_weight.delete(0, "end")
        self._set_text(self.bmi_result, "")

    # ---------------- Sleep ----------------
    def _build_sleep_tab(self):
        tab = self._make_tab()
        self.notebook.add(tab, text="  Sleep  ")

        content = tk.Frame(tab, bg=self.BG)
        content.pack(fill="both", expand=True, padx=16, pady=16)

        self.sleep_input_card = self._card(content)
        self.sleep_input_card.pack(fill="x", pady=(0, 14))

        self.sleep_inputs_title = ttk.Label(
            self.sleep_input_card, style="Section.TLabel"
        )
        self.sleep_inputs_title.pack(anchor="w", padx=20, pady=(18, 12))

        form = tk.Frame(self.sleep_input_card, bg=self.CARD)
        form.pack(fill="x", padx=20, pady=(0, 18))

        self.lbl_sleep_hours = ttk.Label(form, style="Body.TLabel")
        self.lbl_sleep_hours.pack(side="left", padx=(0, 12))

        self.sleep_hours = ttk.Entry(
            form,
            width=20,
            style="Modern.TEntry"
        )
        self.sleep_hours.pack(side="left")

        actions = self._build_action_row(content)

        self.btn_sleep_analyze = ttk.Button(
            actions,
            style="Primary.TButton",
            command=self._on_sleep_analyze
        )
        self.btn_sleep_analyze.pack(side="left")

        self.btn_sleep_clear = ttk.Button(
            actions,
            style="Secondary.TButton",
            command=self._on_sleep_clear
        )
        self.btn_sleep_clear.pack(side="left", padx=10)

        result_card = self._card(content)
        result_card.pack(fill="both", expand=True)

        self.sleep_results_title = ttk.Label(
            result_card, style="Section.TLabel"
        )
        self.sleep_results_title.pack(anchor="w", padx=20, pady=(18, 4))

        self.sleep_result = self._make_result_text(result_card, height=9)

    def _on_sleep_analyze(self):
        t = TRANSLATIONS.get(self.current_lang, TRANSLATIONS["TR"])

        try:
            hours = parse_float(
                self.sleep_hours.get(),
                "field_sleep",
                self.current_lang
            )
            insight = analyze_sleep(hours)

            cat, msg, translated_tips = translate_sleep_data(
                str(insight.category),
                str(insight.message),
                insight.tips,
                self.current_lang,
                hours=hours
            )

            tips_str = "\n".join(
                [f"• {tip}" for tip in translated_tips]
            )

            text = (
                f"{t['res_sleep']}: {hours:.1f} "
                f"{t['res_hours_unit']}\n"
                f"{t['res_category']}: {cat}\n\n"
                f"{t['res_summary']}:\n{msg}\n\n"
                f"{t['res_tips']}:\n{tips_str}\n"
            )

            self._set_text(self.sleep_result, text)

        except Exception as e:
            messagebox.showerror(
                t["err_title"],
                translate_error(e, self.current_lang)
            )

    def _on_sleep_clear(self):
        self.sleep_hours.delete(0, "end")
        self._set_text(self.sleep_result, "")

    # ---------------- Water ----------------
    def _build_water_tab(self):
        tab = self._make_tab()
        self.notebook.add(tab, text="  Water  ")

        content = tk.Frame(tab, bg=self.BG)
        content.pack(fill="both", expand=True, padx=16, pady=16)

        self.water_input_card = self._card(content)
        self.water_input_card.pack(fill="x", pady=(0, 14))

        self.water_inputs_title = ttk.Label(
            self.water_input_card, style="Section.TLabel"
        )
        self.water_inputs_title.pack(anchor="w", padx=20, pady=(18, 12))

        form = tk.Frame(self.water_input_card, bg=self.CARD)
        form.pack(fill="x", padx=20, pady=(0, 18))

        self.lbl_water_weight = ttk.Label(form, style="Body.TLabel")
        self.lbl_water_weight.pack(side="left", padx=(0, 12))

        self.water_weight = ttk.Entry(
            form,
            width=20,
            style="Modern.TEntry"
        )
        self.water_weight.pack(side="left")

        actions = self._build_action_row(content)

        self.btn_water_estimate = ttk.Button(
            actions,
            style="Primary.TButton",
            command=self._on_water_estimate
        )
        self.btn_water_estimate.pack(side="left")

        self.btn_water_clear = ttk.Button(
            actions,
            style="Secondary.TButton",
            command=self._on_water_clear
        )
        self.btn_water_clear.pack(side="left", padx=10)

        result_card = self._card(content)
        result_card.pack(fill="both", expand=True)

        self.water_results_title = ttk.Label(
            result_card, style="Section.TLabel"
        )
        self.water_results_title.pack(anchor="w", padx=20, pady=(18, 4))

        self.water_result = self._make_result_text(result_card, height=9)

    def _on_water_estimate(self):
        t = TRANSLATIONS.get(self.current_lang, TRANSLATIONS["TR"])

        try:
            w = parse_float(
                self.water_weight.get(),
                "field_weight",
                self.current_lang
            )
            insight = analyze_water_intake(w)

            msg, translated_tips = translate_water_data(
                str(insight.liters),
                insight.tips,
                self.current_lang
            )

            tips_str = "\n".join(
                [f"• {tip}" for tip in translated_tips]
            )

            text = (
                f"{t['field_weight']}: "
                f"{insight.weight_kg:.1f} kg\n"
                f"{t['res_water_need']}: {insight.liters} L\n\n"
                f"{t['res_summary']}:\n{msg}\n\n"
                f"{t['res_tips']}:\n{tips_str}\n"
            )

            self._set_text(self.water_result, text)

        except Exception as e:
            messagebox.showerror(
                t["err_title"],
                translate_error(e, self.current_lang)
            )

    def _on_water_clear(self):
        self.water_weight.delete(0, "end")
        self._set_text(self.water_result, "")


if __name__ == "__main__":
    app = MicroInsightsApp()
    app.mainloop()
