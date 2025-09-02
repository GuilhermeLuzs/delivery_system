from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario

class RegistroForm(UserCreationForm):
    # Adicionando campos que não fazem parte do UserCreationForm padrão
    email = forms.EmailField(required=True)
    endereco = forms.CharField(widget=forms.Textarea)
    
    class Meta(UserCreationForm.Meta):
        # A classe Meta agora herda de UserCreationForm.Meta para incluir os campos padrão
        model = Usuario
        fields = ['username', 'email', 'endereco']

    def save(self, commit=True):
        # Sobrescrevendo o método save para lidar com os campos extras
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.endereco = self.cleaned_data['endereco']
        user.tipo = 'cliente'
        if commit:
            user.save()
        return user

class PerfilForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['username', 'email', 'endereco', 'saldo']