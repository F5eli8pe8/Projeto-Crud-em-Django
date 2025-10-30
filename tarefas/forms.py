from django import forms
from .models import TarefaModel #Ele vai procurar nessa pasta o models.py e pegar o TarefaModel

class TarefaForm(forms.ModelForm):
    class Meta:
        model = TarefaModel
        fields = ['titulo', 'descricao', 'concluida']