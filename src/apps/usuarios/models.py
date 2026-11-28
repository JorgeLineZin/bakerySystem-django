from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    telefone = models.CharField("Telefone", max_length=20, blank=True)

    def __str__(self) -> None:
        return self.get_full_name() or self.username


class Endereco(models.Model):
    usuario = models.ForeignKey(
        Usuario, on_delete=models.CASCADE, related_name="enderecos"
    )
    cep = models.CharField("CEP", max_length=9)
    lagradouro = models.CharField("Rua/Avenida", max_length=150)
    numero = models.CharField("Número", max_length=20)
    complemento = models.CharField("Complemento", max_length=100, blank=True)
    bairro = models.CharField("Bairro", max_length=100)
    principal = models.BooleanField("Endereço principal", default=False)

    class Meta:
        verbose_name = "Endereço"
        verbose_name_plural = "Endereços"

    def __str__(self) -> None:
        return f"{self.lagradouro}, {self.numero} - {self.bairro}"
