from unittest.mock import patch

from django.test import TestCase


class PracticeTests(TestCase):
    def test_book(self):
        self.assertContains(self.client.get('/'), '/book/')
        self.assertContains(self.client.get('/book/'), 'Каштанка')

    @patch('practice.views.dog_breeds', return_value=['chow', 'dingo'])
    @patch(
        'practice.views.dog_image', side_effect=lambda breed: f'/{breed}.jpg'
    )
    def test_dogs(self, image, breeds):
        page = self.client.post('/dogs/', {'breeds': 'chow, Dingo, chow, cat'})
        self.assertContains(page, '/chow.jpg', count=1)
        self.assertContains(page, '/dingo.jpg')
        self.assertContains(page, 'Неизвестная порода: cat')

    @patch('practice.views.pokemon')
    def test_team(self, lookup):
        lookup.side_effect = lambda name: {
            'name': name,
            'hp': 10,
            'attack': 25,
            'defense': 10,
            'speed': 5,
        }
        page = self.client.get('/pokemon/search/', {'name': 'a'})
        self.assertEqual(page.context['found']['name'], 'a')
        for name in ('a', 'A', 'b'):
            self.client.post('/pokemon/add/', {'name': name})
        self.assertEqual(len(self.client.session['team']), 2)
        url = '/pokemon/battle/'
        page = self.client.post(url, {'first': 'a', 'second': 'a'})
        self.assertContains(page, 'Выберите двух разных')
        page = self.client.post(url, {'first': 'a', 'second': 'b'})
        self.assertContains(page, 'Результат: a')
        self.client.post('/pokemon/remove/', {'name': 'a'})
        self.assertEqual(
            [p['name'] for p in self.client.session['team']], ['b']
        )
