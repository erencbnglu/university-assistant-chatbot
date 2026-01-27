# Akademik Takvim Chatbotu (Rasa)

Bu proje, Beykoz Üniversitesi akademik süreçlerine yönelik soruları yanıtlayabilen Rasa tabanlı bir Türkçe chatbot uygulamasıdır. Kullanıcıdan gelen mesajlar doğal dil işleme (NLP) teknikleri ile analiz edilir, intent ve slot’lar çıkarılır ve konuşma akışı Rasa Core tarafından yönetilir. Chatbot, statik bilgilendirmeleri hazır yanıtlar (responses) üzerinden sunarken; akademik takvim, ders tarihleri ve hesaplama gerektiren senaryolarda custom action’lar aracılığıyla dinamik cevaplar üretir. Akademik takvim verileri SQLite veritabanında tutulur ve dönem (Güz/Bahar) ile etkinlik bilgisine göre sorgulanır. Proje kapsamında ara sınavlar, final sınavları, ders kayıt tarihleri, derslerin başlangıç ve bitiş günleri gibi bilgiler doğal dilde sorulabilir. Ayrıca kullanıcıdan alınan not ortalamasına göre harf notu hesaplama ve üniversite yerleşkelerine ait konum bilgilerini sunma özellikleri de bulunmaktadır. Sistem hem terminal üzerinden hem de REST API kullanan basit bir web arayüzü üzerinden çalıştırılabilir. Bu proje, Rasa framework’ü kullanılarak geliştirilen, veritabanı destekli ve gerçek senaryoya dayanan bir yapay zekâ chatbot örneğidir.


```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
Takvim veritabanını oluşturmak/güncellemek için (opsiyonel ama `takvim.db` yoksa gerekli):
```bash
python veritabani.py
```
Modeli eğit:
```bash
rasa train
```
Çalıştırma için iki terminal aç 
```bash
# Terminal 1: custom actions (5055)
source venv/bin/activate
rasa run actions --debug

# Terminal 2: rasa server (5005)
source venv/bin/activate
rasa run --debug --enable-api --cors "*"
```
Terminalden hızlı test:
```bash
source venv/bin/activate
rasa shell --debug
```
Web arayüzünden test: `index.html` dosyasını tarayıcıda aç, mesaj gönderdiğinde `script.js` REST endpoint’e POST atar ve cevapları ekranda gösterir.


