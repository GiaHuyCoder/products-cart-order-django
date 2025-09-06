from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from cart.models import CartItem
from .models import Order,OrderItem
# Create your views here.

@login_required
def checkout(request):
    cart = CartItem.objects.filter(user=request.user)
    if not cart:
        return redirect("cart_view")
    
    total = sum(item.product.price * item.quantity for item in cart)
    
    order = Order.objects.create(user=request.user,total_price=total)
    
    for item in cart:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price =item.product.price
        )
        
    cart.delete()
    
    return render(request,"order/checkout_success.html",{"order":order})

