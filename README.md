# Üniversite Asistanı

Beykoz Üniversitesi öğrencileri için geliştirdiğim Türkçe sohbet asistanı. Staj, akademik kadro, yerleşke, akademik takvim ve öğrenci işleriyle ilgili soruları doğal dilde yanıtlar. Bitirme projem olarak geliştirdim.

<p><picture>
  <source media="(max-width: 600px)" srcset="gorsel/chatbot-tel.png">
  <img src="gorsel/chatbot.png" width="100%" alt="Üniversite asistanıyla üç sohbet: staj belgeleri, mühendislik fakültesinin akademik kadrosu ve üniversitenin yerleşkeleri.">
</picture></p>

<sub>Görseldeki sohbetler, çalışan asistanın gerçek yanıtlarıdır.</sub>

## Nasıl Çalışır

### Doğal dil anlama

Rasa'nın DIET modeli, Türkçe mesajları 36 niyet arasında sınıflandırır. Karakter düzeyindeki özellikler, Türkçenin ek yapısına ve yazım farklılıklarına karşı dayanıklılığı artırır.

### Diyalog yönetimi

Kural tabanlı ve öğrenen politikalar birlikte çalışır. Belirli akışlar kurallarla yürür, konuşmanın bağlamı TED modeliyle değerlendirilir.

### Dinamik yanıtlar

Akademik takvim soruları, Python ile yazılmış özel aksiyonlar üzerinden SQLite veritabanından yanıtlanır. Web arayüzü asistana REST API ile bağlanır.

### Güven eşiği

Asistan, emin olmadığı sorularda tahmin üretmez; kullanıcıyı üniversitenin resmi kaynağına yönlendirir.

## Kurulum

```bash
pip install -r requirements.txt
python veritabani.py
rasa train
```

Aksiyon sunucusu ve asistan ayrı terminallerde çalışır:

```bash
rasa run actions
rasa run --enable-api --cors "*"
```

Ardından `index.html` tarayıcıda açılır.

## Teknolojiler

`Python` `Rasa` `SQLite` `JavaScript` `HTML` `CSS`
