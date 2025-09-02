from django import forms
from .models import Produto

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco', 'img', 'status']
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 3}),
        }