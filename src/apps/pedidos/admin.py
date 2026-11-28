from django.contrib import admin
from .models import AvaliacaoPedido, ItemPedido, Pedido

class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ("subtotal",)

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        "codigo_retirada",
        "usuario",
        "tipo_recebimento",
        "horario_agendado",
        "status",
        "total",
    )
    list_filter = ("status", "tipo_recebimento", "criado_em")
    list_editable = ("status",)
    search_fields = ("codigo_retirada", "usuario_username", "usuario__first_name")
    readonly_fields = ("codigo_retirada", "criado_em", "total")
    inlines = [ItemPedidoInline]

@admin.register(AvaliacaoPedido)
class AvaliacaoPedidoAdmin(admin.ModelAdmin):
    list_display = ("pedido", "nota", "comentario", "criado_em")
    list_filter= ("nota", "criado_em")
    readonly_fields = ("pedido", "nota", "comentario", "criado_em")
