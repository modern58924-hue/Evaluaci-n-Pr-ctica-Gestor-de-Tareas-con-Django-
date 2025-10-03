from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Tarea

# Listar las tareas que se agregan 
class TareaListaView(ListView):
    model = Tarea
    template_name = 'tareas/tarea_lista.html'
    context_object_name = 'tareas'

# muestra la descripcion de cada tarea 

class TareaDetalleView(DetailView):
    model = Tarea
    template_name = 'tareas/tarea_detalle.html'
    context_object_name = 'tarea'

# las siguientes 3 class permiten crear, editar y eliminar las tares listadas 
class TareaCrearView(CreateView):
    model = Tarea
    template_name = 'tareas/tarea_formulario.html'
    fields = ['titulo', 'descripcion', 'prioridad', 
              'vigente', 'fecha_limite']
    success_url = reverse_lazy('tareas:lista')



# Editar 
class TareaEditarView(UpdateView):
    model = Tarea
    template_name = 'tareas/tarea_formulario.html'
    fields = ['titulo', 'descripcion', 'prioridad', 
              'vigente', 'fecha_limite']
    success_url = reverse_lazy('tareas:lista')


# Eliminar
class TareaEliminarView(DeleteView):
    model = Tarea
    template_name = 'tareas/tarea_confirmar_eliminacion.html'
    success_url = reverse_lazy('tareas:lista')



