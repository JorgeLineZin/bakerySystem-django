from django import forms
from django.utils import timezone
from usuarios.models import Endereco

from .models import AvaliacaoPedido, Pedido


class CheckoutForm(forms.ModelForm):
    horario_agendado = forms.DateTimeField(
        label="Horário desejado para retirada ou entrega",
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local", "class": "form-control"},
            format="%Y-%m-%dT%H:%M",
        ),
        input_formats=["%Y-%m-%dT%H:%M"],
    )

    class Meta:
        model = Pedido
        fields = (
            "tipo_recebimento",
            "endereco_entrega",
            "horario_agendado",
            "observacoes",
        )
        widgets = {
            "tipo_recebimento": forms.Select(attrs={"class": "form-select"}),
            "endereco_entrega": forms.Select(attrs={"class": "form-select"}),
            "observacoes": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex.: Pão mais moreninho, troco para 50...",
                }
            ),
        }

    def __init__(self, *args, usuario=None, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        if usuario is not None:
            enderecos = Endereco.objects.filter(usuario=usuario)
            self.fields["endereco_entrega"].queryset = enderecos
            principal = enderecos.filter(principal=True).first()
            if principal:
                self.fields["endereco_entrega"].initial = principal

    def clean_horario_agendado(self):
        horario = self.cleaned_data["horario_agendado"]
        if horario <= timezone.now():
            raise forms.ValidationError("Escolha um horário futuro para o pedido.")
        return horario

    def clean(self):
        cleaned_data = super().clean()
        tipo = cleaned_data.get("tipo_recebimento")
        endereco = cleaned_data.get("endereco_entrega")

        if tipo == Pedido.TipoRecebimento.ENTREGA and not endereco:
            self.add_error(
                "endereco_entrega", "Selecione ou cadastre um endereço para entrega."
            )
        if tipo == Pedido.TipoRecebimento.RETIRADA:
            cleaned_data["endereco_entrega"] = None
        return cleaned_data


class AvaliacaoForm(forms.ModelForm):
    NOTAS_CHOICES = [
        (5, "5 -  Excelente"),
        (4, "4 - Muito bom"),
        (3, "3 = Regular"),
        (2, "2 - Abaixo do esperado"),
        (1, "1 - Ruim"),
    ]

    nota = forms.TypedChoiceField(
        label="Nota para a qualidade dos produtos",
        choices=NOTAS_CHOICES,
        coerce=int,
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    class Meta:
        model = AvaliacaoPedido
        fields = ("nota", "comentario")
        widgets = {
            "comentario": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Conte como estava a textura, temperatura atendimento ou entrega...",
                }
            )
        }
