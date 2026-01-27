from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import sqlite3
from rasa_sdk.events import UserUtteranceReverted
from difflib import get_close_matches

# Akademik takvim eşleştirme
def normalize_etkinlik(etkinlik_raw: str, etkinlik_listesi: list) -> str:
    etkinlik = etkinlik_raw.lower().strip()

    # Öncelikli eşleştirmeler
    eslestirmeler = {
        "final": "yarıyıl sonu sınavları",
        "final sınavı": "yarıyıl sonu sınavları",
        "final sınavları": "yarıyıl sonu sınavları",
        "ara sınav": "ara sınavlar",
        "ara sınavlar": "ara sınavlar",
        "ders kayıt": "ders kayıtları",
        "kayıtlar": "ders kayıtları",
        "ders başlama": "ders başlangıcı",
        "dersler ne zaman başlıyor": "ders başlangıcı",
        "başlangıç": "ders başlangıcı",
    }

    for k, v in eslestirmeler.items():
        if k in etkinlik:
            return v

    # Eğer kullanıcı sadece 'sınav' veya 'sınavlar' dedi ise, etkinlik_listesi içinde 'sınav' geçenleri ara
    if "sınav" in etkinlik or "sinav" in etkinlik:
        if "ara" in etkinlik:
            return "ara sınavlar"
        if "final" in etkinlik or "yarıyıl" in etkinlik or "yariyil" in etkinlik:
            return "yarıyıl sonu sınavları"

        sinavlar = [e for e in etkinlik_listesi if "sınav" in e or "sinav" in e]
        if sinavlar:
            return sinavlar[0]

    # Son olarak benzerlik eşleştirmesi
    eslesenler = get_close_matches(etkinlik, etkinlik_listesi, n=1, cutoff=0.7)
    return eslesenler[0] if eslesenler else etkinlik

class ActionEtkinlikTarihi(Action):
    def name(self) -> Text:
        return "action_etkinlik_tarihi"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        user_message_raw = tracker.latest_message.get('text').lower()

        donem = None
        if "güz" in user_message_raw:
            donem = "Güz"
        elif "bahar" in user_message_raw:
            donem = "Bahar"

        if not donem:
            dispatcher.utter_message(text="❗ Lütfen güz veya bahar dönemi belirterek sorun.")
            return []

        mesaj_clean = user_message_raw.replace("güz dönemi", "").replace("bahar dönemi", "").replace("güz", "").replace("bahar", "").strip()

        conn = sqlite3.connect("takvim.db")
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT etkinlik FROM takvim")
        etkinlikler = [row[0].lower() for row in cursor.fetchall()]

        etkinlik = normalize_etkinlik(mesaj_clean, etkinlikler)

        cursor.execute("""
            SELECT baslangic_tarihi, bitis_tarihi 
            FROM takvim 
            WHERE donem=? AND lower(etkinlik)=?""", (donem, etkinlik))
        result = cursor.fetchone()
        conn.close()

        if result:
            baslangic, bitis = result
            dispatcher.utter_message(
                text=f"📌 {donem} Dönemi - {etkinlik.title()} {baslangic} - {bitis} tarihleri arasındadır."
            )
        else:
            dispatcher.utter_message(text="❗ Bu etkinlikle ilgili bilgi bulunamadı.")

        return []

class ActionYerleskeler(Action):
    def name(self) -> Text:
        return "action_yerleskeler"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        mesaj = """
📍 <b>Rektörlük Yerleşkesi</b><br />
<a href="https://maps.app.goo.gl/DusWiQSuSFc66Xp96" target="_blank">📌 Konum için tıklayın</a><br /><br />

📍 <b>Kavacık Yerleşkesi</b><br />
<a href="https://maps.app.goo.gl/X1Pef2GT8GeRQbaFA" target="_blank">📌 Konum için tıklayın</a><br /><br />

📍 <b>Lisans Yerleşkesi</b><br />
<a href="https://maps.app.goo.gl/EwUAn8AmH3zhxUqB7" target="_blank">📌 Konum için tıklayın</a><br /><br />

📍 <b>Hazırlık Yerleşkesi</b><br />
<a href="https://maps.app.goo.gl/41oghWKSTgUDVDfM8" target="_blank">📌 Konum için tıklayın</a><br /><br />

📍 <b>Mehmet Şevket Paşa Yerleşkesi</b><br />
Konum bilgisi bulunmamaktadır.
"""

        dispatcher.utter_message(text=mesaj, markdown=False)
        return []



class ActionHarfNotuHesapla(Action):
    def name(self) -> Text:
        return "action_harf_notu_hesapla"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        try:
            ortalama = float(tracker.latest_message.get("text"))
        except ValueError:
            dispatcher.utter_message(text="Lütfen geçerli bir sayısal ortalama gir.")
            return []

        if 90 <= ortalama <= 100:
            harf = "AA", 4.0, "Mükemmel"
        elif 80 <= ortalama <= 89:
            harf = "BA", 3.5, "Çok İyi"
        elif 73 <= ortalama <= 79:
            harf = "BB", 3.0, "İyi"
        elif 66 <= ortalama <= 72:
            harf = "CB", 2.5, "Orta"
        elif 60 <= ortalama <= 65:
            harf = "CC", 2.0, "Yeterli"
        elif 55 <= ortalama <= 59:
            harf = "DC", 1.5, "Geçer"
        elif 50 <= ortalama <= 54:
            harf = "DD", 1.0, "Geçer"
        elif 36 <= ortalama <= 49:
            harf = "FD", 0.5, "Başarısız"
        else:
            harf = "FF", 0.0, "Başarısız"

        dispatcher.utter_message(
            text=f"📘 Ortalaman: {ortalama}\n📌 Harf Notun: {harf[0]} ({harf[1]}) - {harf[2]}"
        )
        return []


class ActionDerslerinSonGunu(Action):
    def name(self) -> Text:
        return "action_derslerin_son_gunu"

    def run(self, dispatcher, tracker, domain):
        donem = tracker.get_slot("donem")

        if donem and "güz" in donem.lower():
            mesaj = "🗓️ Güz Dönemi Derslerin Son Günü: 8 Ocak 2025 Çarşamba"
        elif donem and "bahar" in donem.lower():
            mesaj = "🗓️ Bahar Dönemi Derslerin Son Günü: 28 Mayıs 2025 Çarşamba"
        else:
            mesaj = "❗ Lütfen güz veya bahar dönemi belirterek sorun."

        dispatcher.utter_message(text=mesaj)
        return []

class ActionFallback(Action):
    def name(self) -> str:
        return "action_fallback"

    async def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Bu konuda net bir bilgim yok. Dilersen [beykoz.edu.tr](https://www.beykoz.edu.tr) sitesinden detaylara ulaşabilirsin.")
        return [UserUtteranceReverted()]