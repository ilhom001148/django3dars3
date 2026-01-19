from django.db import models

class Phone(models.Model):
    title=models.CharField(max_length=50)
    price=models.DecimalField(decimal_places=2,max_digits=10)
    image=models.ImageField(upload_to='images/',null=True,blank=True)
    color=models.CharField(max_length=30)
    storage=models.IntegerField()
    ram=models.IntegerField()
    desc=models.TextField(blank=True, null=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title