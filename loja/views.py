
from django.shortcuts import render
from .models import Produto


def index(request):
    produtos = Produto.objects.all()

    return render(request, 'loja/index.html', {
        'produtos': produtos
    })

def detalhe_produto(request, produto_id):
    produto = Produto.objects.get(id=produto_id)

    return render(request, 'loja/detalhe.html', {
        'produto': produto
    })
