from django.db import models

# Create your models here.
class Category(models.Model):
    """
        Category definition
    """
    CAT_CH0ICE = (
        ("TECH","technology"),
        ("EDU","education"),
        ("SPORT","sports"),
        ("LIFESTYLE","lifestyle"),
    )

    name = models.CharField(max_length=30, choices= CAT_CH0ICE, null=True, blank=True)

    class Meta:
       verbose_name_plural = "Categories"

    def __str__(self):
        return self.name



class Author(models.Model):
    first_name = models.CharField(max_length=20, null=True, blank=True)
    last_name = models.CharField(max_length=20, null=True, blank=True)
    bio = models.TextField()

    # blog_category = models.ManyToManyField()
    def __str__(self):
        return self.first_name


class Blog(models.Model):
    """
        ---Blog table: Connects with Category...
        foreign key is used to link the table
    """
    
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='blog_img', null=True, blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # Relationships: one to many
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return F"{self.title}"
    

class GeneralInfo(models.Model):
    company_name = models.CharField(max_length=200, default= "Company Name")
    location = models.CharField(max_length=300)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    open_hours = models.CharField(max_length=100, blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)

 

class Reply(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=200)
    website = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


