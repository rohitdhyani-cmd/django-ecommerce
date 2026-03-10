from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from store.models import Product
from orders.models import Order, OrderItem

@login_required
def buy_now(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        payment_method = request.POST.get("payment_method", "COD")

        # Create order
        order = Order.objects.create(
            user=request.user,
            total_amount=product.price,
            payment_method=payment_method,
            status="Completed" if payment_method == "COD" else "Pending"
        )

        # Add product to order items
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            price=product.price
        )

        messages.success(request, "Order placed successfully!")
        return redirect("orders:my_orders")  # user can see all orders

    return render(request, "orders/payment.html", {"product": product})

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "orders/my_orders.html", {"orders": orders})