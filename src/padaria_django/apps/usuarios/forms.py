from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Endereco, Usuario


class CadastroUsuarioForm(UserCreationForm):
    first_name = forms.CharField(label="Nome completo", max_length=150)
    email = forms.EmailField(label="E=mail")
    telefone = forms.CharField(label="Telefone / WhatsApp", max_length=20)

    class Meta(UserCreationForm.Meta):
        model = Usuario
        fields = ("username", "first_name", "email", "telefone")

    def __init__(self, *args, **kwargs) -> None:  # noqa: ANN002, ANN003
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class EnderecoForm(forms.ModelForm):
    class Meta:
        model = Endereco
        fields = ("cep", "lagradouro", "numero", "complemento", "bairro", "principal")

    def __init__(self, *args, **kwargs) -> None:  # noqa: ANN002, ANN003
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "principal":
                field.widget.attrs["class"] = "form-control"
            else:
                field.widget.attrs["class"] = "form-check-input"
