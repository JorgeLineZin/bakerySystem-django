from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import CadastroUsuarioForm, EnderecoForm


def cadastro(request):  # noqa: ANN001, ANN201
    if request.user.is_authenticated:
        return redirect("core:home")

    proxima_url = request.GET.get("next") or request.POST.get("next") or ""

    if request.method == "POST":
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, f"Bem-Vindo(a), {usuario.first_name}!")
            if proxima_url and url_has_allowed_host_and_scheme(
                proxima_url, allowed_hosts={request.get_host()}
            ):
                return redirect(proxima_url)
            return redirect("core:home")
    else:
        form = CadastroUsuarioForm()

    return render(
        request, "usuarios/cadastro.html", {"form": form, "next": proxima_url}
    )


@login_required
def cadastrar_endereco(request):  # noqa: ANN001, ANN201
    proxima_url = request.GET.get("next") or request.POST.get("next") or ""

    if request.method == "POST":
        form = EnderecoForm(request.POST)
        if form.is_valid():
            endereco = form.save(commit=False)
            endereco.usuario = request.user
            if endereco.principal:
                request.user.enderecos.update(principal=False)
            endereco.save()
            messages.success(request, "Endereço cadastrado com sucesso.")
            if proxima_url and url_has_allowed_host_and_scheme(
                proxima_url, allowed_hosts={request.get_host()}
            ):
                return redirect("pedidos:checkout")
    else:
        form = EnderecoForm()

    return render(
        request, "usuarios/endereco_form.html", {"form": form, "next": proxima_url}
    )
