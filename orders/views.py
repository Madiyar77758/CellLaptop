from django.shortcuts import redirect, render
from catalog.models import Product
from .models import Order, OrderItem


def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        return redirect("catalog:cart")

    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        email = request.POST.get("email", "").strip()
        address = request.POST.get("address", "").strip()
        comment = request.POST.get("comment", "").strip()

        if not full_name or not phone:
            return render(request, "orders/checkout.html", {"error": "Укажите имя и телефон."})

        order = Order.objects.create(
            full_name=full_name, phone=phone, email=email, address=address, comment=comment
        )

        ids = [int(k) for k in cart.keys()]
        products = Product.objects.filter(id__in=ids)

        for p in products:
            qty = int(cart.get(str(p.id), 0))
            if qty <= 0:
                continue
            OrderItem.objects.create(
                order=order,
                product_id=p.id,
                title=p.title,
                price=p.price,
                qty=qty,
            )

        request.session["cart"] = {}
        request.session.modified = True

        return redirect("orders:success", order_id=order.id)

    return render(request, "orders/checkout.html")


def success(request, order_id):
    return render(request, "orders/success.html", {"order_id": order_id})


from django.shortcuts import render

# Create your views here.
