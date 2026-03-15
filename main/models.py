from django.db import models
from django.contrib.auth.models import AbstractUser


class Admin(AbstractUser):
    yosh = models.IntegerField()
    ish_vaqti = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Suv(models.Model):
    brend = models.CharField(max_length=100)
    narx = models.FloatField()
    litr = models.IntegerField()
    batafsil = models.TextField()

    def __str__(self):
        return self.brend


class Mijoz(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    manzil = models.CharField(max_length=200)
    qarz = models.FloatField(default=0)

    def __str__(self):
        return self.ism


class Haydovchi(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    smena = models.CharField(max_length=50)

    def __str__(self):
        return self.ism


class Buyurtma(models.Model):
    suv = models.ForeignKey(Suv, on_delete=models.CASCADE)
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    sana = models.DateTimeField(auto_now_add=True)
    miqdor = models.IntegerField()
    umumiy_narx = models.FloatField()
    admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    haydovchi = models.ForeignKey(Haydovchi, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.mijoz} - {self.suv}"