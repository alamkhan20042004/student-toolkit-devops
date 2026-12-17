import unittest
from app import app

class WebTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
    def test_home(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Student Toolkit', response.data)
    def test_health(self):
        self.assertEqual(self.client.get('/health').json['status'], 'ok')
    def test_gpa(self):
        response = self.client.post('/', data={'module':'gpa','credits':['3','1'],'grades':['4','2']})
        self.assertIn(b'3.50 / 4.00', response.data)
    def test_attendance(self):
        self.assertIn(b'80.00%', self.client.post('/', data={'module':'attendance','achieved':'24','total':'30'}).data)
    def test_marks(self):
        self.assertIn(b'85.00%', self.client.post('/', data={'module':'marks','achieved':'85','total':'100'}).data)
    def test_validation(self):
        self.assertIn(b'Total must be positive', self.client.post('/', data={'module':'marks','achieved':'2','total':'0'}).data)
