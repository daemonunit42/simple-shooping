from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from .models import Product, SlideProduct
from .forms import ProductForm
import random

# --------------------------
# 🔧 Cart Helpers
# --------------------------
def get_cart(request):
    return request.session.get('cart', {})

def save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True

# --------------------------
# 🏠 Home View
# --------------------------
def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {'products': products})

# --------------------------
# 🔍 Product Detail
# --------------------------
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'store/product_detail.html', {'product': product})

# --------------------------
# ➕ Add to Cart
# --------------------------
@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = get_cart(request)
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    save_cart(request, cart)
    messages.success(request, f"'{product.name}' added to cart!")
    return redirect('home')

# --------------------------
# 🛒 Cart View
# --------------------------
@login_required(login_url='login')
def cart_view(request):
    cart = get_cart(request)
    cart_items = []
    total_price = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        item_total = product.price * quantity
        cart_items.append({
            'id': product_id,
            'product': product,
            'quantity': quantity,
            'total_price': round(item_total, 2),
        })
        total_price += item_total

    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'total_price': round(total_price, 2),
    })

# --------------------------
# ♻️ Update Cart
# --------------------------
@csrf_exempt
@login_required(login_url='login')
def update_cart(request, product_id):
    if request.method == 'POST':
        cart = get_cart(request)
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart[str(product_id)] = quantity
        else:
            cart.pop(str(product_id), None)
        save_cart(request, cart)
    return redirect('cart')

# --------------------------
# ❌ Remove from Cart
# --------------------------
@login_required(login_url='login')
def remove_from_cart(request, product_id):
    cart = get_cart(request)
    if str(product_id) in cart:
        del cart[str(product_id)]
        save_cart(request, cart)
    return redirect('cart')

# --------------------------
# 🛒 Buy Now
# --------------------------
@csrf_exempt
@login_required(login_url='login')
def buy_now(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    request.session['buy_now'] = {
        'id': product.id,
        'name': product.name,
        'price': float(product.price),
    }
    return redirect('checkout')

# --------------------------
# ✅ Checkout View
# --------------------------
@login_required(login_url='login')
def checkout_view(request):
    request.session['cart'] = {}  # Clear cart
    return render(request, 'store/order_success.html')

# --------------------------
# 🔐 Login View
# --------------------------
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('home')
        else:
            if not User.objects.filter(username=username).exists():
                messages.error(request, "User doesn't exist. Please create an account.")
                return redirect('signup')
            messages.error(request, 'Invalid username or password.')
            return redirect('login')

    return render(request, 'registration/login.html')

# --------------------------
# 🔓 Logout View
# --------------------------
def logout_view(request):
    logout(request)
    request.session.flush()
    messages.success(request, "You have successfully logged out.")
    return redirect('home')

# --------------------------
# 🆕 Signup View
# --------------------------
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not username or not password:
            messages.error(request, "All fields are required.")
            return redirect('signup')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Account already exists. Please login.")
            return redirect('login')

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully! You can now log in.")
        return redirect('login')

    return render(request, 'registration/signup.html')

# --------------------------
# 🛠️ Admin Dashboard
# --------------------------
@login_required(login_url='login')
def admin_dashboard(request):
    products = Product.objects.all()
    users = User.objects.all()
    slides = SlideProduct.objects.all()
    return render(request, 'store/admin_dashboard.html', {
        'products': products,
        'users': users,
        'slides': slides,
    })

# --------------------------
# ➕ Add Product
# --------------------------
@csrf_exempt
@login_required(login_url='login')
def add_product(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        image = request.FILES.get('image')

        if not (name and price and image):
            return JsonResponse({'success': False, 'message': 'All fields are required!'})

        Product.objects.create(name=name, price=price, image=image)
        return JsonResponse({'success': True, 'message': 'Product added successfully!'})

    return render(request, 'store/add_product.html', {'form': ProductForm()})

# --------------------------
# ✏️ Edit Product
# --------------------------
@login_required(login_url='login')
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'store/edit_product.html', {'form': form, 'product': product})

# --------------------------
# 🗑️ Delete Product
# --------------------------
@login_required(login_url='login')
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        product.delete()
        return redirect('admin_dashboard')
    return render(request, 'store/delete_product.html', {'product': product})

# --------------------------
# ➕ Add Slide Product
# --------------------------
@csrf_exempt
@login_required(login_url='login')
def add_slide(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        image = request.FILES.get('image')
        SlideProduct.objects.create(title=title, image=image)
        return JsonResponse({'success': True, 'message': 'Slide product added!'})
    return JsonResponse({'success': False, 'message': 'Invalid request'})

# --------------------------
# 🗑️ Delete Slide Product
# --------------------------
@login_required(login_url='login')
def delete_slide(request, slide_id):
    try:
        slide = SlideProduct.objects.get(id=slide_id)
        slide.delete()
    except SlideProduct.DoesNotExist:
        pass
    return redirect('admin_dashboard')

# --------------------------
# 🔐 Forgot Password UI
# --------------------------
def forgot_password_view(request):
    return render(request, 'registration/forgot_password.html')

# --------------------------
# 📧 Send OTP
# --------------------------
def send_otp_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        otp = random.randint(100000, 999999)

        subject = 'Your ShopZone OTP Code'
        message = f'Your OTP code is: {otp}'
        from_email = 'your-email@gmail.com'
        recipient_list = [email]

        send_mail(subject, message, from_email, recipient_list)
        request.session['otp'] = otp
        request.session['email'] = email

        return redirect('verify_otp')

    return render(request, 'store/send_otp.html')

# --------------------------
# 👤 Profile View
# --------------------------
@login_required(login_url='login')
def profile_view(request):
    return render(request, 'store/profile.html', {'user': request.user})

@login_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'store/edit_product.html', {'form': form, 'product': product})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})