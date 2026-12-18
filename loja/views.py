from django.shortcuts import render, get_object_or_404
from .models import Produto


def index(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/index.html', {
        'produtos': produtos
    })


def detalhe_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    return render(request, 'loja/detalhe.html', {
        'produto': produto
    })