from django.db import models

# Create your models here.

class Profile(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='profile/')
    created_at= models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name

class project(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    created_add=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    

class ContactMessage(models.Model):
    fullname=models.CharField(max_length=200)
    phone_number=models.CharField(max_length=15)
    email=models.EmailField()
    message=models.CharField()
    sent_at=models.DateTimeField(auto_now_add=True)  


    def __str__(self):
        return f"message from{self.fullname} and <{self.email}>"