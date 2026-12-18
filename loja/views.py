from django.shortcuts import render, get_object_or_404, redirect
from .models import Produto
from decimal import Decimal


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


def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)

    carrinho = request.session.get('carrinho', {})
    produto_id = str(produto.id)

    carrinho[produto_id] = carrinho.get(produto_id, 0) + 1

    request.session['carrinho'] = carrinho

    return redirect('carrinho')


def carrinho(request):
    itens = []
    total = Decimal('0.00')

    produtos = Produto.objects.filter(
        id__in=request.session.get('carrinho', {}).keys()
    )

    for produto in produtos:
        quantidade = request.session['carrinho'][str(produto.id)]
        subtotal = produto.preco * quantidade

        itens.append({
            'produto': produto,
            'quantidade': quantidade,
            'subtotal': subtotal
        })

        total += subtotal

    return render(request, 'loja/carrinho.html', {
        'itens': itens,
        'total': total
    })


def finalizar_compra(request):
    request.session['carrinho'] = {}
    return render(request, 'loja/obrigado.html')