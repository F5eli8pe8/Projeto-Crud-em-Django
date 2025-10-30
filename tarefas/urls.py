from django.urls import path
from . import views

app_name= "tarefas"


urlpatterns = [
    path("", views.tarefas_home, name="tarefas_home"),
    path("adicionar/", views.tarefas_adicionar, name="adicionar_tarefa"),
    path("remover/<int:id>", views.remover, name="remover"),
    path("editar/<int:id>", views.editar, name="editar"),
]