from django.shortcuts import get_object_or_404, redirect, render
from .models import Category, Product


def _get_cart(request):
    return request.session.setdefault("cart", {})  # {"product_id": qty}


def product_list(request):
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    products = Product.objects.all()
    categories = Category.objects.all()

    if q:
        products = products.filter(title__icontains=q)

    if cat:
        products = products.filter(category__slug=cat)

    return render(request, "catalog/home.html", {
        "products": products,
        "categories": categories,
        "q": q,
        "cat": cat,
    })


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()
    categories = Category.objects.all()
    return render(request, "catalog/home.html", {
        "products": products,
        "categories": categories,
        "cat": slug,
        "q": "",
        "category_title": category.name,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "catalog/product_detail.html", {"product": product})


def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = _get_cart(request)
    key = str(product.id)
    cart[key] = cart.get(key, 0) + 1
    request.session.modified = True
    return redirect("catalog:cart")


def cart_remove(request, product_id):
    cart = _get_cart(request)
    key = str(product_id)
    if key in cart:
        del cart[key]
        request.session.modified = True
    return redirect("catalog:cart")


def cart_view(request):
    cart = _get_cart(request)
    ids = [int(k) for k in cart.keys()]
    products = Product.objects.filter(id__in=ids)

    items = []
    total = 0
    for p in products:
        qty = int(cart.get(str(p.id), 0))
        line_total = p.price * qty
        total += line_total
        items.append({"product": p, "qty": qty, "line_total": line_total})

    return render(request, "catalog/cart.html", {"items": items, "total": total})


from django.shortcuts import render

# Create your views here.
