from django import forms
from .models import TarefaModel
from .models import CategoriaModel

class TarefaForm(forms.ModelForm): #essa função do django permite uma maior facilidade de criação de um forms direcionado para o nosso models do DB
    class Meta:
        model = TarefaModel
        fields = ['nome', 'descricao', 'concluida']

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = CategoriaModel
        fields = ['nome']