from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# ✅ Unified Product model
class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    
    # Extra features
    is_available = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    
    # ✅ For slider on homepage
    show_in_slider = models.BooleanField(default=False)
    slider_image = models.ImageField(upload_to='slider/', blank=True, null=True)

    def __str__(self):
        return self.name

# ✅ Slide Product model for slider-only content (optional)
class SlideProduct(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='slides/')

    def __str__(self):
        return self.title

# ✅ Extended User Profile with profile picture
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_pic = models.ImageField(upload_to='profile_pics/', default='default.jpg')

    def __str__(self):
        return self.user.username

# ✅ Persistent Cart model
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_total_cart_price(self):
        return sum(item.get_total_price() for item in self.cartitem_set.all())

    def __str__(self):
        return f"Cart of {self.user.username if self.user else 'Guest'}"

# ✅ Cart Item
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.user.username if self.user else 'Guest'} - {self.product.name} ({self.quantity})"

    def get_total_price(self):
        return self.quantity * self.product.price

# ✅ Order
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    address = models.TextField()
    is_paid = models.BooleanField(default=False)
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

# ✅ Password Reset OTP
class PasswordResetOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"OTP for {self.user.username} - {self.otp}"
