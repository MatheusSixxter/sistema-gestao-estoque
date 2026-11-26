from django.db import models
from products.models import Product

class Outflow(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='products')
    quantity = models.IntegerField()
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at'] #esse - significa de forma: do mais novo pra o mais antigo.


    def __str__(self):
        return str(self.product)
