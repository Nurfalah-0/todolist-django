from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Todo


class TodoModelTests(TestCase):
    def test_str_marks_completion(self):
        done = Todo.objects.create(title='Beli susu', is_completed=True)
        pending = Todo.objects.create(title='Cuci mobil')
        self.assertEqual(str(done), '✓ Beli susu')
        self.assertEqual(str(pending), '○ Cuci mobil')

    def test_new_todo_defaults(self):
        todo = Todo.objects.create(title='Tugas baru')
        self.assertFalse(todo.is_completed)
        self.assertIsNotNone(todo.created_at)
        self.assertIsNotNone(todo.updated_at)

    def test_ordering_is_newest_first(self):
        first = Todo.objects.create(title='pertama')
        second = Todo.objects.create(title='kedua')
        self.assertEqual(list(Todo.objects.all()), [second, first])


class TodoListTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.active = Todo.objects.create(title='Beli groceries', description='telur dan susu')
        cls.done = Todo.objects.create(title='Bayar listrik', is_completed=True)

    def test_page_renders(self):
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_list.html')
        self.assertContains(response, 'Beli groceries')
        self.assertContains(response, 'Bayar listrik')

    def test_counts_cover_every_todo(self):
        response = self.client.get(reverse('todo_list'))
        counts = response.context['counts']
        self.assertEqual(counts['total'], 2)
        self.assertEqual(counts['completed'], 1)
        self.assertEqual(counts['active'], 1)
        self.assertEqual(counts['percent'], 50)

    def test_status_filter(self):
        response = self.client.get(reverse('todo_list'), {'status': 'active'})
        self.assertEqual([t.pk for t in response.context['todos']], [self.active.pk])

        response = self.client.get(reverse('todo_list'), {'status': 'done'})
        self.assertEqual([t.pk for t in response.context['todos']], [self.done.pk])

    def test_unknown_status_falls_back_to_all(self):
        response = self.client.get(reverse('todo_list'), {'status': 'bogus'})
        self.assertEqual(response.context['status'], 'all')
        self.assertEqual(len(response.context['todos']), 2)

    def test_search_matches_title_and_description(self):
        response = self.client.get(reverse('todo_list'), {'q': 'susu'})
        self.assertEqual([t.pk for t in response.context['todos']], [self.active.pk])

        response = self.client.get(reverse('todo_list'), {'q': 'listrik'})
        self.assertEqual([t.pk for t in response.context['todos']], [self.done.pk])

    def test_search_without_result_is_empty(self):
        response = self.client.get(reverse('todo_list'), {'q': 'tidak-ada'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['todos']), 0)

    def test_pagination(self):
        for index in range(12):
            Todo.objects.create(title=f'tambahan {index}')
        response = self.client.get(reverse('todo_list'), {'page': 2})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['is_paginated'])
        self.assertEqual(response.context['page_obj'].number, 2)

    def test_out_of_range_page_is_404(self):
        response = self.client.get(reverse('todo_list'), {'page': 99})
        self.assertEqual(response.status_code, 404)


class TodoCreateTests(TestCase):
    def test_get_form(self):
        response = self.client.get(reverse('todo_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_form.html')

    def test_post_creates_todo(self):
        response = self.client.post(
            reverse('todo_create'),
            {'title': 'Tugas dari form', 'description': 'catatan'},
        )
        self.assertRedirects(response, reverse('todo_list'))
        todo = Todo.objects.get(title='Tugas dari form')
        self.assertEqual(todo.description, 'catatan')
        self.assertFalse(todo.is_completed)

    def test_blank_title_is_rejected(self):
        before = Todo.objects.count()
        response = self.client.post(reverse('todo_create'), {'title': '   '})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Todo.objects.count(), before)
        self.assertIn('title', response.context['form'].errors)


class TodoUpdateAndDeleteTests(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(title='Judul lama', description='lama')

    def test_update_changes_fields(self):
        response = self.client.post(
            reverse('todo_update', args=[self.todo.pk]),
            {'title': 'Judul baru', 'description': 'baru', 'is_completed': 'on'},
        )
        self.assertRedirects(response, reverse('todo_list'))
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Judul baru')
        self.assertTrue(self.todo.is_completed)

    def test_update_of_missing_todo_is_404(self):
        response = self.client.get(reverse('todo_update', args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_delete_confirmation_page(self):
        response = self.client.get(reverse('todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Judul lama')

    def test_delete_removes_todo(self):
        response = self.client.post(reverse('todo_delete', args=[self.todo.pk]))
        self.assertRedirects(response, reverse('todo_list'))
        self.assertFalse(Todo.objects.filter(pk=self.todo.pk).exists())


class TodoToggleTests(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(title='Toggle saya')

    def test_toggle_flips_state_and_redirects(self):
        response = self.client.post(reverse('todo_toggle', args=[self.todo.pk]))
        self.assertRedirects(response, reverse('todo_list'))
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.is_completed)

    def test_toggle_ajax_returns_json_stats(self):
        response = self.client.post(
            reverse('todo_toggle', args=[self.todo.pk]),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload['status'], 'success')
        self.assertTrue(payload['is_completed'])
        self.assertEqual(payload['total'], 1)
        self.assertEqual(payload['completed'], 1)
        self.assertEqual(payload['active'], 0)
        self.assertEqual(payload['percent'], 100)

    def test_toggle_requires_post(self):
        response = self.client.get(reverse('todo_toggle', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 405)

    def test_toggle_of_missing_todo_is_404(self):
        response = self.client.post(reverse('todo_toggle', args=[9999]))
        self.assertEqual(response.status_code, 404)


class TodoApiTests(TestCase):
    def test_api_lists_todos_as_json(self):
        Todo.objects.create(title='API satu', description='deskripsi')
        Todo.objects.create(title='API dua', is_completed=True)

        response = self.client.get(reverse('todo_api_list'))
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload['status'], 'success')
        self.assertEqual(len(payload['data']), 2)

        row = payload['data'][0]
        self.assertEqual(
            set(row),
            {'id', 'title', 'description', 'is_completed', 'created_at', 'updated_at'},
        )
        # JsonResponse must have serialised the datetimes to strings.
        self.assertIsInstance(row['created_at'], str)


class AdminTests(TestCase):
    def test_admin_requires_login(self):
        response = self.client.get(reverse('admin:index'))
        self.assertEqual(response.status_code, 302)

    def test_superuser_sees_todo_admin(self):
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        self.client.login(username='admin', password='admin123')
        response = self.client.get(reverse('admin:todos_todo_changelist'))
        self.assertEqual(response.status_code, 200)
