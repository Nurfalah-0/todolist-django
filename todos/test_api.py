from django.test import TestCase
from django.urls import reverse

from .models import Todo


class TodoApiTests(TestCase):
    def test_list_and_create_todo(self):
        response = self.client.post(
            reverse('todo_api_collection'),
            data={'title': 'Test API', 'is_completed': False},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        todo_id = response.json()['data']['id']

        response = self.client.get(reverse('todo_api_collection'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['data'][0]['id'], todo_id)

    def test_detail_update_toggle_and_delete(self):
        todo = Todo.objects.create(title='Awal')

        response = self.client.get(reverse('todo_api_detail', args=[todo.pk]))
        self.assertEqual(response.status_code, 200)

        response = self.client.patch(
            reverse('todo_api_detail', args=[todo.pk]),
            data={'title': 'Diubah', 'is_completed': True},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['data']['is_completed'])

        response = self.client.post(reverse('todo_api_toggle', args=[todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()['data']['is_completed'])

        response = self.client.delete(reverse('todo_api_detail', args=[todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Todo.objects.filter(pk=todo.pk).exists())

    def test_create_requires_title(self):
        response = self.client.post(
            reverse('todo_api_collection'),
            data={'description': 'Tanpa judul'},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)
