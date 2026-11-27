from django.urls import path
from . import views

urlpatterns = [
    # Web views
    path('', views.TodoListView.as_view(), name='todo_list'),
    path('create/', views.TodoCreateView.as_view(), name='todo_create'),
    path('<int:pk>/edit/', views.TodoUpdateView.as_view(), name='todo_update'),
    path('<int:pk>/delete/', views.TodoDeleteView.as_view(), name='todo_delete'),
    path('<int:pk>/toggle/', views.toggle_todo, name='todo_toggle'),
    
    # API endpoints
    path('api/list/', views.todo_api_list, name='todo_api_list'),
    path('api/todos/', views.todo_api_list, name='todo_api_collection'),
    path('api/todos/<int:pk>/', views.todo_api_detail, name='todo_api_detail'),
    path('api/todos/<int:pk>/toggle/', views.todo_api_toggle, name='todo_api_toggle'),
]
