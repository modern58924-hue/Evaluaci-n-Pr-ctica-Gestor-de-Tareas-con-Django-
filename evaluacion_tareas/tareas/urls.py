from django.urls import path
from . import views

app_name = 'tareas'

urlpatterns = [
    path('', views.TareaListaView.as_view(), name='lista'),
    path('crear/', views.TareaCrearView.as_view(), name='crear'),
    path('<int:pk>/', views.TareaDetalleView.as_view(), name='detalle'),
    path('<int:pk>/editar/', views.TareaEditarView.as_view(), name='editar'),
    path('<int:pk>/eliminar/', views.TareaEliminarView.as_view(), name='eliminar'),
]
