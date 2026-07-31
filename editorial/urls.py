from django.urls import path
from . import views

urlpatterns = [
    path('', views.portada, name='portada'),
    path('articulo/<slug:slug>/', views.articulo, name='articulo'),
    path('editor/', views.editor, name='editor_crear'),
    path('editor/editar/<slug:slug>/', views.editor, name='editor_editar'),
    path('panel/', views.panel, name='panel'),
    path('switch-role/<str:role_name>/', views.switch_role, name='switch_role'),
]
