from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Endereco, Usuario


class EnderecoInline(admin.TabularInline):
    model = Endereco
    extra = 0


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ("username", "email", "first_name", "telefone", "is_staff")
    fieldsets = UserAdmin.fieldsets + (("Contato", {"fields": ("telefone",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Contato", {"fields": ("telefone",)}),)
    inlines = [EnderecoInline]
