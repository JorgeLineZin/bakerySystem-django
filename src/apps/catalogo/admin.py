from django.contrib import admin

from .models import Categoria, Fornada, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome", "slug")
    prepopulated_fields = {"slug": ("nome",)}


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = (
        "nome",
        "categoria",
        "preco",
        "estoque_disponivel",
        "eh_pao",
        "ativo",
    )
    list_filter = ("categoria", "eh_pao", "ativo")
    list_editable = ("preco", "estoque_disponivel", "ativo")
    search_fields = ("nome", "descricao")


@admin.register(Fornada)
class FornadaAdmin(admin.ModelAdmin):
    list_display = (
        "produto",
        "horario_previsto",
        "quantidade_produzida",
        "status",
        "atualizado_em",
    )
    list_filter = ("status", "produto")
    list_editable = ("status",)
