from django.db import models

# Create your models here.
class Members(models.Model):
    firstname=models.CharField(max_length=255)
    lastname=models.CharField(max_length=255)
    phone= models.IntegerField(null=True)
    joined=models.DateField(null=True)

    def __str__(Self):
        return f"{Self.firstname} {Self.lastname}"       
