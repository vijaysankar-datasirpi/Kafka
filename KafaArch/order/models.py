from django.db import models

class Order(models.Model):
    order_id=models.UUIDField(primary_key=True)
    product_name=models.CharField(max_length=25)
    amount=models.IntegerField()