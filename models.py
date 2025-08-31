from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Product Name")
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Enter product price")
    category = models.CharField(
        max_length=50,
        choices=[('food', 'Food'), ('drink', 'Drink'), ('other', 'Other')],
        default='other'
    )
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-price']
