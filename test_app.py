import unittest
from unittest.mock import patch
import app

class TestChat(unittest.TestCase):
    @patch.object(app,'KEY','')
    def test_local(self):
        for q,title in [('ESP32 gagal terhubung ke Wi-Fi','STA'),('Pesan MQTT tidak masuk','loop'),('DHT22 terbaca NaN','DHTtester'),('HC-SR04','Pinouts')]:
            self.assertIn(title,app.ask(q)['docs'][0]['title'])
        self.assertEqual(app.ask('Bagaimana konfigurasi sensor BME680?')['mode'],'Data tidak tersedia')
        self.assertEqual(app.ask('Bagaimana membuat aplikasi kasir?')['mode'],'Di luar topik')

    @patch.object(app,'KEY','fake')
    @patch.object(app,'generate',return_value='Cek SSID')
    def test_context(self,generate):
        result=app.ask('ESP32 gagal terhubung ke Wi-Fi')
        self.assertEqual(result['answer'],'Cek SSID')
        self.assertIn('WiFi.begin',generate.call_args.args[1]['text'])


    @patch.object(app,'generate')
    def test_guard(self,generate):
        for q in ['Sensor BME680 untuk ESP32?', 'Buat aplikasi kasir']:
            self.assertFalse(app.ask(q)['docs'])
        generate.assert_not_called()

    @patch.object(app,'VECTOR')
    def test_ranking(self,index):
        index.search.return_value={0:0.0,1:1.0}
        self.assertIn('Scan',app.retrieve('WiFi')[1][0]['title'])
        index.search.assert_called_once_with('WiFi',len(app.DOCS))

    def test_sources(self):
        for doc in app.DOCS:
            self.assertTrue(doc['url'].startswith('https://'))
            self.assertTrue(doc['text'].strip())
