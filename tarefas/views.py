from django.shortcuts import render, redirect, get_object_or_404
from .forms import TarefaForm
from django.http import HttpRequest
from .models import TarefaModel
# Create your views here.

def tarefas_home(request):
 contexto = {
    "nome": "Usuario",
    "tarefas": TarefaModel.objects.all()
 }

 return render(request,'tarefas/home.html', contexto) 

def tarefas_adicionar(request: HttpRequest):
   if request.method == "POST":
      formulario = TarefaForm(request.POST)
      if formulario.is_valid():
         formulario.save()  #aqui ele salva no banco de dados
         return redirect("tarefas:tarefas_home")
   contexto ={
     "form": TarefaForm()
   } 
   return render(request, 'tarefas/adicionar.html', contexto)

def remover(request: HttpRequest, id):
   tarefa = get_object_or_404(TarefaModel, id=id)
   tarefa.delete()
   return redirect("tarefas:tarefas_home")

def editar(request: HttpRequest, id):
   tarefa = get_object_or_404(TarefaModel, id=id)
   if request.method == "POST":
      formulario = TarefaForm(request.POST, instance=tarefa)
      if formulario.is_valid():
         formulario.save()
         return redirect("tarefas:tarefas_home")
      
   formulario = TarefaForm(instance=tarefa)
   contexto = {
         'form': formulario
      }
   return render(request, 'tarefas/editar.html', contexto)