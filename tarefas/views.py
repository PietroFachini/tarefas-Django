from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from .forms import TarefaForm, CategoriaForm
from .models import TarefaModel, CategoriaModel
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
        categoria = CategoriaForm(request.POST, prefix="categoria")

        formulario_valido = formulario.is_valid() #deixei tudo validado de uma vez pra facilitar a vida
        categoria_valida = categoria.is_valid()

        if formulario_valido and categoria_valida:
            with transaction.atomic():
                categoria_salva = categoria.save()
                tarefa = formulario.save(commit=False)
                tarefa.categoria = categoria_salva
                tarefa.save()
                #tudo isso para salvar a categoria junto com a tarefa
            return(redirect('tarefas:home'))
    else:
        formulario = TarefaForm()
        categoria = CategoriaForm(prefix="categoria")

    return render(request, "tarefas/adicionar.html", {
        "form": formulario,
        "cat": categoria,
    })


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
