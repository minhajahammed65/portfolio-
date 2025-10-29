from django.db import models

# Create your models here.

class Portfolio(models.Model):
    image=models.ImageField(upload_to='image/',blank=True,null=True)
    hlw_text=models.CharField(max_length=100)
    Short_dricribe=models.CharField(max_length=250)
    About_Me=models.TextField()
    my_email=models.EmailField()
    my_number=models.CharField()
    
    def __str__(self):
        return self.hlw_text

class Skills(models.Model):
    skills_name=models.CharField(max_length=100)
    Percentage =models.IntegerField()
    
    def __str__(self):
        return self.skills_name
    
# project model tag 
class Tag(models.Model):
        
    name = models.CharField(max_length=100, unique=True)
    classes = models.CharField(max_length=200,default='bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-200')
        
    def __str__(self):
        return self.name
    
# project Model
class Project(models.Model):
     image=models.ImageField(upload_to='image/',blank=True,null=True)
     title=models.CharField(max_length=100)
     descriptions=models.TextField()
     tags = models.ManyToManyField(Tag,blank=True)
     live_demo_url=models.URLField(blank=True,null=True)    
     github_url=models.URLField(blank=True,null=True) 
        
     def __str__(self):
        return self.title
    