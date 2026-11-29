from django.contrib import admin, messages
from django.db.models import F
from django.utils.html import format_html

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
        "indicador_estoque",
        "eh_pao",
        "ativo",
    )
    list_filter = ("categoria", "eh_pao", "ativo")
    list_editable = ("preco", "estoque_disponivel", "ativo")
    search_fields = ("nome", "descricao")
    fieldsets = (
        (
            "Informações do Produto",
            {"fields": ("categoria", "nome", "descricao", "imagem")},
        ),
        (
            "Preço e Produção",
            {"fields": ("preco", "estoque_disponivel", "eh_pao", "ativo")},
        ),
    )

    @admin.display(description="Situação")
    def indicador_estoque(self, obj):
        if obj.estoque_disponivel == 0:
            cor, texto = "#dc3545", "Esgotado"
        elif obj.estoque_disponivel <= 5:
            cor, texto = "#d97706", "Estoque baixo"
        else:
            cor, texto = "#198754", "Normal"
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 8px; border-radius:12px; font-size:11px; font-weight:600;">{}</span>',
            cor,
            texto,
        )


@admin.action(description="Marcar como Quentinho e somar lote ao estoque")
def concluir_fornada_e_abastecer(modeladmin, request, queryset):
    atualizadas = 0
    for fornada in queryset.select_related("produto"):
        if fornada.status != Fornada.Status.DISPONIVEL:
            Produto.objects.filter(pk=fornada.produto_id).update(
                estoque_disponivel=F("estoque_disponivel")
                + fornada.quantidade_produzida
            )
            fornada.status = Fornada.Status.DISPONIVEL
            fornada.save(update_fields=["status", "atualizado_em"])
            atualizadas += 1
    messages.success(
        request,
        f"{atualizadas} fornada(s) marcada(s) como disponível e adicionada(s) ao estoque.",
    )


@admin.action(description="Marcar fornadas selecionadas como Esgotadas")
def marcar_fornada_esgotada(modeladmin, request, queryset):
    queryset.update(status=Fornada.Status.ESGOTADO)


@admin.register(Fornada)
class FornadaAdmin(admin.ModelAdmin):
    list_display = (
        "produto",
        "horario_previsto",
        "quantidade_produzida",
        "badge_status",
        "atualizado_em",
    )
    list_filter = ("status", "produto")
    actions = [concluir_fornada_e_abastecer, marcar_fornada_esgotada]

    @admin.display(description="Status da Fornada", ordering="status")
    def badge_status(self, obj):
        cores = {
            Fornada.Status.ASSANDO: "#d97706",
            Fornada.Status.DISPONIVEL: "#198754",
            Fornada.Status.ESGOTADO: "#6c757d",
        }
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 10px; border-radius:12px; font-size:11px; font-weight:600;">{}</span>',
            cores.get(obj.status, "#6c757d"),
            obj.get_status_display(),
        )
