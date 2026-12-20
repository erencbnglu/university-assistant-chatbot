# Üniversite Asistanı

Beykoz Üniversitesi için geliştirdiğim Türkçe, yapay zekâ destekli sohbet asistanı. Staj, akademik kadro, yerleşke, akademik takvim ve öğrenci işleriyle ilgili soruları doğal dilde yanıtlar.

<p><picture>
  <source media="(max-width: 600px)" srcset="gorsel/chatbot-tel.png">
  <img src="gorsel/chatbot.png" width="100%" alt="Üniversite asistanıyla üç sohbet: staj belgeleri, mühendislik fakültesinin akademik kadrosu ve üniversitenin yerleşkeleri.">
</picture></p>

<sub>Görseldeki sohbetler, çalışan asistanın gerçek yanıtlarıdır.</sub>

## Mimari

### Doğal Dil Anlama (NLU)

Rasa'nın DIET modeli, Türkçe mesajları 36 niyet arasında sınıflandırır. Karakter düzeyindeki özellikler, Türkçenin ek yapısına ve yazım farklılıklarına karşı dayanıklılık sağlar.

### Diyalog Yönetimi

Kural tabanlı ve öğrenen politikalar birlikte çalışır. Belirli akışlar kurallarla yürür; konuşmanın bağlamı TED modeliyle değerlendirilir.

### Dinamik Yanıtlar

Akademik takvim soruları, Python ile yazılmış özel aksiyonlar üzerinden SQLite veritabanından yanıtlanır. Web arayüzü asistana REST API ile bağlanır.

### Güven Eşiği

Asistan emin olmadığı sorularda tahmin üretmez; kullanıcıyı üniversitenin resmi kaynağına yönlendirir.

## Kurulum ve Çalıştırma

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

## Teknoloji Yığını

`Python` `Rasa` `SQLite` `JavaScript` `HTML` `CSS`
