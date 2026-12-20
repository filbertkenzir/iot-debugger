# IoT Debugger

**Filbert Kenzi Raditya · KSM AIoT UPN Veteran Jakarta · Capstone AI Systems 2026**

Mahasiswa yang mengalami kendala di praktikum ESP32 sering harus mencari satu langkah pemeriksaan di beberapa manual. IoT Debugger memilih bagian panduan yang sesuai dengan gejala, lalu menyusun langkah pemeriksaan berbahasa Indonesia beserta tautan sumber. Aplikasi tidak membaca perangkat fisik.

## Menjalankan di Windows

1. Gunakan Python 3.11 64-bit dengan Tkinter dan pip. Buka folder proyek dan klik dua kali **Mulai.cmd**. Peluncur membuat lingkungan virtual dan memasang dependensi dari requirements.txt.
2. Masukkan kunci dari [Groq Console](https://console.groq.com/keys) di dialog lokal. Alternatifnya, salin .env.example menjadi .env lalu isi GROQ_API_KEY. Jangan menimpa .env yang sudah ada.
3. Tunggu unduhan model pertama dan pembuatan indeks. Browser membuka port lokal yang tersedia. Biarkan jendela server aktif. Gunakan tombol Buka chatbot bila tab tertutup.
4. Klik contoh ESP32, periksa label Groq dan ChromaDB, lalu buka kutipan panduan. Jika Groq gagal, aplikasi hanya menampilkan teks sumber dengan label pencarian lokal. Periksa kunci, jaringan dan kuota sebelum demo.

Untuk instalasi manual dari PowerShell di direktori proyek, jalankan

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe launch.py
~~~

## Alur RAG

1. **docs.json** memuat 15 potongan yang diringkas manual per topik. Setiap bagian memiliki judul, URL, isi, kata kunci dan tag.
2. **rag.py** mengubah judul, tag dan isi menjadi embedding all-MiniLM-L6-v2 dengan ONNX bawaan Chroma. PersistentClient menyimpan vektor, isi dan metadata dalam .chroma. Perubahan isi JSON menghasilkan koleksi baru saat server dijalankan ulang.
3. **app.py** menyaring topik dan kode perangkat yang tidak dikenal. Untuk koleksi kecil ini, Chroma menghitung kemiripan kosinus terhadap seluruh koleksi. Kandidat yang cocok dengan kata kunci diperingkat berdasarkan 65% kemiripan semantik dan 35% kosinus berbobot IDF. Bobot ini merupakan pilihan desain awal.
4. Satu potongan terbaik dan pertanyaan dikirim ke openai/gpt-oss-20b melalui Groq. Model diminta menyatakan bila bukti kurang. Server mengambil URL langsung dari metadata lokal.
5. **index.html** menampilkan jawaban, sumber dan teks konteks. Riwayat hanya ada di tab aktif. Setiap pertanyaan diproses mandiri.

Pencocokan kata kunci dapat melewatkan sinonim atau pertanyaan lintas perangkat. Jangan memasukkan kata sandi, token atau data pribadi. Kunci disimpan di .env lokal dan dikecualikan dari Git bersama .venv, indeks dan log.

## Sumber materi

- Espressif Arduino Core untuk [Wi-Fi](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/wifi.html), [GPIO](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/gpio.html), [ADC](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html) dan [I2C](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/i2c.html)
- Adafruit untuk [DHT11/DHT22](https://learn.adafruit.com/dht/using-a-dhtxx-sensor-with-arduino) dan [HC-SR04](https://learn.adafruit.com/ultrasonic-sonar-distance-sensors/pinouts)
- Contoh [PubSubClient mqtt_basic](https://github.com/knolleary/pubsubclient/blob/master/examples/mqtt_basic/mqtt_basic.ino)

## Uji demo

Jalankan **python -m unittest -v** untuk tes lokal termasuk simulasi pemeringkatan dan pemanggilan model. Uji integrasi dilakukan terpisah di browser.

| Pertanyaan | Hasil yang diharapkan |
|---|---|
| Kenapa ESP32 gagal terhubung ke Wi-Fi? | Langkah pemeriksaan koneksi dan sumber Espressif |
| Bagaimana konfigurasi sensor BME680? | Informasi belum tersedia |
| Bagaimana membuat aplikasi kasir? | Penolakan di luar topik |

Setelah instalasi, jalankan `.\.venv\Scripts\python.exe verify_rag.py` untuk memeriksa dimensi vektor, jumlah dokumen, dan hasil pencarian ESP32, DHT22, MQTT serta I2C menggunakan model lokal tanpa meminta jawaban Groq.

## Bukti pengujian di Chrome

| Jawaban dengan sumber | Data tidak tersedia | Di luar cakupan |
|---|---|---|
| ![ESP32 dan sumber Espressif](screenshots/1.png) | ![Sensor BME680 belum tersedia](screenshots/2.png) | ![Pertanyaan aplikasi kasir ditolak](screenshots/3.png) |

Pengujian dilakukan pada Windows dengan Python 3.11.9, ChromaDB 1.5.9 dan tokenizers 0.22.1. Skenario pertama memakai Groq. Dua skenario negatif ditangani oleh pemeriksaan lokal sebelum panggilan API.
