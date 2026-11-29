from django import forms
from .models import TarefaModel

class TarefaForm(forms.ModelForm): #essa função do django permite uma maior facilidade de criação de um forms direcionado para o nosso models do DB
    class Meta:
        model = TarefaModel
        fields = ['nome', 'descricao', 'concluida']