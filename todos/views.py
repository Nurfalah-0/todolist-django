import json
from urllib.parse import urlencode

from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods, require_POST
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import TodoForm
from .models import Todo


def _todo_stats():
    """Ringkasan progres dari seluruh tugas, bukan hanya halaman aktif."""
    aggregate = Todo.objects.aggregate(
        total=Count('id'),
        completed=Count('id', filter=Q(is_completed=True)),
    )
    total = aggregate['total'] or 0
    completed = aggregate['completed'] or 0
    return {
        'total': total,
        'completed': completed,
        'active': total - completed,
        'percent': round(completed * 100 / total) if total else 0,
    }


class TodoListView(ListView):
    """View untuk menampilkan todo, lengkap dengan filter dan pencarian."""
    model = Todo
    template_name = 'todos/todo_list.html'
    context_object_name = 'todos'
    paginate_by = 10

    def get_status(self):
        status = self.request.GET.get('status', 'all')
        return status if status in {'all', 'active', 'done'} else 'all'

    def get_query(self):
        return self.request.GET.get('q', '').strip()

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.get_status()
        query = self.get_query()

        if status == 'active':
            queryset = queryset.filter(is_completed=False)
        elif status == 'done':
            queryset = queryset.filter(is_completed=True)

        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | Q(description__icontains=query)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        status = self.get_status()
        query = self.get_query()

        context['form'] = TodoForm()
        context['counts'] = _todo_stats()
        context['status'] = status
        context['query'] = query

        params = {}
        if query:
            params['q'] = query
        if status != 'all':
            params['status'] = status
        context['query_string'] = urlencode(params)

        return context


class TodoCreateView(SuccessMessageMixin, CreateView):
    """View untuk membuat todo baru"""
    model = Todo
    form_class = TodoForm
    template_name = 'todos/todo_form.html'
    success_url = reverse_lazy('todo_list')
    success_message = 'Tugas baru ditambahkan.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Tugas baru'
        return context


class TodoUpdateView(SuccessMessageMixin, UpdateView):
    """View untuk update todo"""
    model = Todo
    form_class = TodoForm
    template_name = 'todos/todo_form.html'
    success_url = reverse_lazy('todo_list')
    success_message = 'Perubahan tugas disimpan.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Ubah tugas'
        return context


class TodoDeleteView(SuccessMessageMixin, DeleteView):
    """View untuk hapus todo"""
    model = Todo
    template_name = 'todos/todo_confirm_delete.html'
    success_url = reverse_lazy('todo_list')
    success_message = 'Tugas telah dihapus.'


@require_POST
def toggle_todo(request, pk):
    """Toggle status todo (selesai/belum selesai)."""
    todo = get_object_or_404(Todo, pk=pk)
    todo.is_completed = not todo.is_completed
    todo.save(update_fields=['is_completed', 'updated_at'])

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        payload = {
            'status': 'success',
            'is_completed': todo.is_completed,
        }
        payload.update(_todo_stats())
        return JsonResponse(payload)

    return redirect('todo_list')


def _todo_payload(todo):
    return {
        'id': todo.id,
        'title': todo.title,
        'description': todo.description,
        'is_completed': todo.is_completed,
        'created_at': todo.created_at,
        'updated_at': todo.updated_at,
    }


def _get_json_body(request):
    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, JsonResponse({
            'status': 'error',
            'message': 'Body harus menggunakan JSON yang valid.',
        }, status=400)

    if not isinstance(body, dict):
        return None, JsonResponse({
            'status': 'error',
            'message': 'Body JSON harus berupa object.',
        }, status=400)

    return body, None


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def todo_api_list(request):
    """Menampilkan semua todo atau membuat todo baru."""
    if request.method == 'POST':
        body, error = _get_json_body(request)
        if error:
            return error

        title = body.get('title')
        if not isinstance(title, str) or not title.strip():
            return JsonResponse({
                'status': 'error',
                'message': 'Field title wajib diisi.',
            }, status=400)

        description = body.get('description', '')
        if description is None:
            description = ''
        if not isinstance(description, str):
            return JsonResponse({
                'status': 'error',
                'message': 'Field description harus berupa string.',
            }, status=400)

        is_completed = body.get('is_completed', False)
        if not isinstance(is_completed, bool):
            return JsonResponse({
                'status': 'error',
                'message': 'Field is_completed harus berupa boolean.',
            }, status=400)

        todo = Todo.objects.create(
            title=title.strip(),
            description=description,
            is_completed=is_completed,
        )
        return JsonResponse({
            'status': 'success',
            'data': _todo_payload(todo),
        }, status=201)

    todos = Todo.objects.all()
    return JsonResponse({
        'status': 'success',
        'data': [_todo_payload(todo) for todo in todos],
    })


@csrf_exempt
@require_http_methods(['GET', 'PUT', 'PATCH', 'DELETE'])
def todo_api_detail(request, pk):
    """Menampilkan, mengubah, atau menghapus satu todo."""
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == 'GET':
        return JsonResponse({
            'status': 'success',
            'data': _todo_payload(todo),
        })

    if request.method == 'DELETE':
        todo.delete()
        return JsonResponse({
            'status': 'success',
            'message': 'Todo berhasil dihapus.',
        }, status=200)

    body, error = _get_json_body(request)
    if error:
        return error

    if 'title' in body:
        title = body['title']
        if not isinstance(title, str) or not title.strip():
            return JsonResponse({
                'status': 'error',
                'message': 'Field title tidak boleh kosong.',
            }, status=400)
        todo.title = title.strip()

    if 'description' in body:
        description = body['description']
        if description is None:
            description = ''
        if not isinstance(description, str):
            return JsonResponse({
                'status': 'error',
                'message': 'Field description harus berupa string.',
            }, status=400)
        todo.description = description

    if 'is_completed' in body:
        is_completed = body['is_completed']
        if not isinstance(is_completed, bool):
            return JsonResponse({
                'status': 'error',
                'message': 'Field is_completed harus berupa boolean.',
            }, status=400)
        todo.is_completed = is_completed

    todo.save()
    return JsonResponse({
        'status': 'success',
        'data': _todo_payload(todo),
    })


@csrf_exempt
@require_http_methods(['POST', 'PATCH'])
def todo_api_toggle(request, pk):
    """Mengubah status selesai todo."""
    todo = get_object_or_404(Todo, pk=pk)
    todo.is_completed = not todo.is_completed
    todo.save(update_fields=['is_completed', 'updated_at'])
    return JsonResponse({
        'status': 'success',
        'data': _todo_payload(todo),
    })
