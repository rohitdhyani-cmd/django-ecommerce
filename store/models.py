from django.db import models

# 1. Category Model: Flipkart ke icons ke liye
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category_icons/', help_text="Upload 64x64 icon for better look")

    def __str__(self):
        return self.name

# 2. Product Model: Main product details
class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    image = models.ImageField(upload_to='products/')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stock = models.IntegerField(default=0)  
    
    # Pricing
    original_price = models.DecimalField(max_digits=10, decimal_places=2) # Bina discount wala price
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)  # Discount ke baad wala price
    
    # Meta data
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    # Isse hum "Best of Electronics" jaise section handle karenge
    is_featured = models.BooleanField(default=False, help_text="Check if you want to show it in trending")

    def __str__(self):
        return self.name

    # Discount Percentage calculate karne ke liye ek extra function
    def get_discount(self):
        if self.original_price > self.selling_price:
            discount = ((self.original_price - self.selling_price) / self.original_price) * 100
            return int(discount)
        return 0
    

