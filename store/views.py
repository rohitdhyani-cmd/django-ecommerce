from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product,Category

# Ye page sabko dikhega (Blank Route)
def welcome(request):
    if request.user.is_authenticated:
        return redirect('home') # Agar pehle se login hai to direct home bhej do
    return render(request, 'store/welcome.html')

def about(request):
    return render(request,'store/about.html')

def contact(request):
    return render(request,'store/contact.html')

# Ye sirf login ke baad dikhega
@login_required(login_url='login')
def home(request):
    categories = Category.objects.all()
    products = Product.objects.filter(is_active=True).order_by('-created_at')
    featured = Product.objects.filter(is_featured=True, is_active=True)[:5]

    context = {
        'categories': categories,
        'products': products,
        'featured': featured,
    }
    return render(request, 'store/home.html', context)

def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'store/product_detail.html', {'product': product})

def category_products(request, id):
    category = Category.objects.get(id=id)
    products = Product.objects.filter(category=category)
    return render(request, 'store/category_products.html', {
        'category': category,
        'products': products
    })
    


