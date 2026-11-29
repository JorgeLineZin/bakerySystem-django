from django.db import models


class Categoria(models.Model):
    nome = models.CharField("Nome", max_length=80)
    slug = models.SlugField("Slug", unique=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["nome"]

    def __str__(self) -> str:
        return self.nome


class Produto(models.Model):
    categoria = models.ForeignKey(
        Categoria, on_delete=models.PROTECT, related_name="produtos"
    )
    nome = models.CharField("Nome", max_length=120)
    descricao = models.TextField("Descrição", blank=True)
    preco = models.DecimalField("Preço (R$)", max_digits=8, decimal_places=2)
    imagem = models.ImageField("Foto", upload_to="produtos/", blank=True, null=True)
    estoque_disponivel = models.PositiveIntegerField("Estoque atual", default=0)
    eh_pao = models.BooleanField("É pão (entra no radar de fornadas)", default=False)
    ativo = models.BooleanField("Ativo no catálogo", default=True)

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["nome"]

    def __str__(self) -> None:
        return self.nome


class Fornada(models.Model):
    class Status(models.TextChoices):
        ASSANDO = "ASSANDO", "No Forno"
        DISPONIVEL = "DISPONIVEL", "Quentinho / Disponível"
        ESGOTADO = "ESGOTADO", "Esgotado"

    produto = models.ForeignKey(
        Produto,
        on_delete=models.CASCADE,
        related_name="fornadas",
        limit_choices_to={"eh_pao": True},
    )
    horario_previsto = models.TimeField("Horário previsto")
    quantidade_produzida = models.PositiveIntegerField("Quantidade da fornada")
    status = models.CharField(
        "Status", max_length=15, choices=Status.choices, default=Status.ASSANDO
    )
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Fornada"
        verbose_name_plural = "Fornadas"
        ordering = ["horario_previsto"]

    def __str__(self) -> str:
        return f"{self.produto.nome} - {self.horario_previsto:%H:%M} ({self.get_status_display()})"
