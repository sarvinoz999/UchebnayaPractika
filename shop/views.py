from django.shortcuts import render, redirect
from datetime import date
from django.db.models import Q
from .models import Product, User, Category, StockItem, Orders, OrderProduct

def main_view(request):
    products = Product.objects.all()

    search_query = request.GET.get("search", "")
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )

    category_id = request.GET.get("category", "")
    if category_id:
        products = products.filter(category_id=category_id)

    ordering = request.GET.get("ordering", "")
    if ordering == "asc":
        products = products.order_by("price")
    elif ordering == "desc":
        products = products.order_by("-price")

    context = {"products": products, "categories": Category.objects.all()}
    return render(request, "main.html", context)


def login(request):
    context = {}
    if request.method == 'POST':
        user = User.objects.filter(login=request.POST.get('username')).first()
        if user:
            request.session['user_login'] = user.login
            request.session['user_username'] = f"{user.second_name} {user.first_name} {user.last_name}"
            request.session['user_role'] = user.role.role if user.role else ""
            request.session['user_id'] = user.id
            return redirect('main')
        context["errors"] = "Такого пользователя не существует"
    return render(request, 'login.html', context)


def logout(request):
    if request.method == "POST":
        request.session.flush()
    return redirect('main')


def product_detail(request, pk):
    product = Product.objects.filter(id=pk).first()
    if product:
        return render(request, "product_detail.html", {"product": product})
    return redirect("main")


def add_to_cart(request):
    if request.method == "POST":
        si_id = request.POST.get("si_id")
        si = StockItem.objects.filter(id=si_id).first()
        if si:
            cart = request.session.get("cart", {})
            si_in_cart = cart.get(si_id, 0)
            if si.quantity_for_order > si_in_cart:
                cart[si_id] = si_in_cart + 1
                request.session["cart"] = cart
    return redirect("cart")


def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for si_id, cart_count in cart.items():
        si = StockItem.objects.filter(id=si_id).first()
        if si:
            price = si.product.actual_price
            items.append({"si": si, "count": cart_count, "sum": price * cart_count})
            total += price * cart_count

    return render(request, 'cart.html', {'items': items, 'total': total})


def confirm_order(request):
    cart = request.session.get('cart', {})
    if request.method == 'POST' and cart:
        order = Orders.objects.create(
            order_date=date.today(),
            user_id=request.session.get('user_id')
        )
        for si_id, cart_count in cart.items():
            si = StockItem.objects.filter(id=si_id).first()
            if si:
                price = si.product.actual_price
                OrderProduct.objects.create(
                    order=order,
                    product=si.product,
                    variant=si.variant,
                    quantity=cart_count,
                    price_per_unit=price
                )
                si.quantity_for_order -= cart_count
                si.save()
        request.session['cart'] = {}
    return redirect("main")


def cancel_order(request):
    request.session["cart"] = {}
    return redirect("main")
