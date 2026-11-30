from django.db import models

# Modelos para envio ao banco de dados

class TarefaModel(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(null=True, blank=True)
    concluida = models.BooleanField(default=False)
    data_criacao = models.DateTimeField(auto_now_add=True)
    categoria = models.ForeignKey('CategoriaModel', on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

class CategoriaModel(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return self.nome