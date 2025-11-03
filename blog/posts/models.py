from django.db import models

# Create your models here.


#create category model
class Category(models.Model):
    name = models.CharField(max_length=100, unique = True)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)

    def __str__(self):
        return self.name




#post model
class Post(models.Model):
    category = models.ForeignKey(Category, on_delete= models.CASCADE)
    name = models.CharField(max_length = 100)
    content = models.TextField()
    author = models.CharField(max_length = 100)
    image = models.URLField()
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)


    def __str__(self):
        return f"{self.name} by {self.author}"