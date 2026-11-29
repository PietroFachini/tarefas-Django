from django.shortcuts import render, redirect, get_object_or_404
from .forms import TarefaForm
from .models import TarefaModel
from django.http import HttpRequest

def tarefas_home(request):
    contexto = {
        'nome': 'Pietro',
        'tarefas':TarefaModel.objects.all()
    }
    return render(request, 'tarefas/home.html', contexto)

def adicionar(request:HttpRequest):#fazendo o tratamento dos dados para o db
    if request.method == "POST":
        formulario = TarefaForm(request.POST)

        if formulario.is_valid(): #valida os dados do formulario enviando para o db e redirecionando para a pagina inicial
            formulario.save()
            return(redirect('tarefas:home'))

    contexto = {
        'form': TarefaForm
    }
    return render(request, 'tarefas/adicionar.html', contexto)


def remover(request:HttpRequest, id):
    tarefa = get_object_or_404(TarefaModel, id=id)#Busca o objeto pelo id e se falhar retorna 404
    tarefa.delete()
    return(redirect('tarefas:home'))

def editar(request:HttpRequest, id):        
    tarefa = get_object_or_404(TarefaModel, id=id)
    formulario = TarefaForm(instance=tarefa)
    contexto = {
        'form':formulario
    }

    if request.method == "POST":
                formulario = TarefaForm(request.POST, instance=tarefa)
        
                if formulario.is_valid(): #valida os dados do formulario enviando para o db e redirecionando para a pagina inicial
                    formulario.save()
                    return(redirect('tarefas:home'))

    return render(request, 'tarefas/editar.html', contexto)
