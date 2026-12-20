"""Run after initial setup. Uses real embeddings without sending data to Groq."""
import unittest
import app

class Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.prepare()

    def test_embeddings(self):
        self.assertEqual(len(app.VECTOR.encode(['ESP32'])[0]),384)
        self.assertEqual(app.VECTOR.collection.count(),len(app.DOCS))

    def test_retrieval(self):
        cases = [('Kenapa ESP32 gagal terhubung ke Wi-Fi?', 'STA'),
                 ('Kenapa sensor DHT22 terbaca NaN?', 'DHTtester'),
                 ('Kenapa pesan MQTT tidak masuk?', 'loop'),
                 ('Bagaimana mengatur pin SDA dan SCL pada I2C?', 'SDA')]
        for question, title in cases:
            with self.subTest(question=question):
                status, docs = app.retrieve(question)
                self.assertEqual(status, 'found')
                self.assertIn(title, docs[0]['title'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
