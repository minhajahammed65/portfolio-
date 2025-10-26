from django.db import models

# Create your models here.

class Portfolio(models.Model):
    image = models.ImageField(upload_to='image/',blank=True,null=True)
    hlw_text =models.CharField(max_length=100)
    Short_dricribe = models.CharField(max_length=250)
    About_Me = models.TextField()
    my_email = models.EmailField()
    my_number = models.CharField()
    
    def __str__(self):
        return self.hlw_text
    
    
class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='image/',blank=True,null=True)
    project_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title

class Skills(models.Model):
    skills_name =models.CharField(max_length=100)
    Percentage  =models.IntegerField()
    
    def __str__(self):
        return self.skills_name
    