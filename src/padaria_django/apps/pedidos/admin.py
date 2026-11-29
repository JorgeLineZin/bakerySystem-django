from django.contrib import admin
from django.utils.html import format_html

from .models import AvaliacaoPedido, ItemPedido, Pedido


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ("subtotal",)


@admin.action(description="Avançar para: Em separação")
def marcar_em_preparo(modeladmin, request, queryset):
    queryset.update(status=Pedido.Status.EM_PREPARO)


@admin.action(description="Avançar para: Pronto para retirada / entrega")
def marcar_pronto(modeladmin, request, queryset):
    queryset.update(status=Pedido.Status.PRONTO)


@admin.action(description="Concluir: Marcar como Finalizado")
def marcar_finalizado(modeladmin, request, queryset):
    queryset.update(status=Pedido.Status.FINALIZADO)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        "codigo_retirada",
        "cliente_contato",
        "tipo_recebimento",
        "horario_agendado",
        "badge_status",
        "valor_total",
    )
    list_filter = ("status", "tipo_recebimento", "horario_agendado")
    list_select_related = ("usuario", "endereco_entrega")
    search_fields = (
        "codigo_retirada",
        "usuario__username",
        "usuario__first_name",
        "usuario__telefone",
    )
    readonly_fields = ("codigo_retirada", "criado_em", "valor_total")
    actions = [marcar_em_preparo, marcar_pronto, marcar_finalizado]
    inlines = [ItemPedidoInline]

    fieldsets = (
        ("Identificação", {"fields": ("codigo_retirada", "status", "criado_em")}),
        (
            "Cliente e Entrega",
            {
                "fields": (
                    "usuario",
                    "tipo_recebimento",
                    "endereco_entrega",
                    "horario_agendado",
                )
            },
        ),
        ("Detalhes do Pedido", {"fields": ("observacoes", "valor_total")}),
    )

    @admin.display(description="Cliente / Telefone", ordering="usuario__first_name")
    def cliente_contato(self, obj):
        nome = obj.usuario.get_full_name() or obj.usuario.username
        tel = obj.usuario.telefone or "sem telefone"
        return f"{nome} ({tel})"

    @admin.display(description="Status", ordering="status")
    def badge_status(self, obj):
        cores = {
            Pedido.Status.PENDENTE: "#d97706",
            Pedido.Status.EM_PREPARO: "#0d6efd",
            Pedido.Status.PRONTO: "#198754",
            Pedido.Status.FINALIZADO: "#6c757d",
            Pedido.Status.CANCELADO: "#dc3545",
        }
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 10px; border-radius:12px; font-size:11px; font-weight:600;">{}</span>',
            cores.get(obj.status, "#6c757d"),
            obj.get_status_display(),
        )

    @admin.display(description="Total")
    def valor_total(self, obj):
        return f"R$ {obj.total:.2f}".replace(".", ",")


@admin.register(AvaliacaoPedido)
class AvaliacaoPedidoAdmin(admin.ModelAdmin):
    list_display = ("pedido", "estrelas", "comentario", "criado_em")
    list_filter = ("nota", "criado_em")
    list_select_related = ("pedido", "pedido__usuario")
    readonly_fields = ("pedido", "nota", "comentario", "criado_em")

    @admin.display(description="Avaliação", ordering="nota")
    def estrelas(self, obj):
        cor = (
            "#198754" if obj.nota >= 4 else ("#d97706" if obj.nota == 3 else "#dc3545")
        )
        return format_html(
            '<strong style="color:{};">{}/5 ★</strong>',
            cor,
            obj.nota,
        )
