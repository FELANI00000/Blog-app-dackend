from django.db import models

class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name



class Blog(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, related_name='blogs', on_delete=models.CASCADE)
    comments_count = models.PositiveIntegerField(default=0)
    likes_count = models.PositiveIntegerField(default=0)


    def __str__(self):
        return self.title

class Comment(models.Model):
    id = models.AutoField(primary_key=True)
    blog = models.ForeignKey(Blog, related_name='comments', on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

   
    class Meta:
        ordering = ['-created_at']
    

    def save(self, *args, **kwargs):
        if self:
            self.blog.comments_count += 1
            self.blog.save()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.text


class Like(models.Model):
    id = models.AutoField(primary_key=True)
    blog = models.ForeignKey(Blog, related_name='likes', on_delete=models.CASCADE)
    user = models.CharField(max_length=100)
    number_of_likes = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('blog', 'user')

    def save(self, *args, **kwargs):
        if self:
            self.blog.likes_count += 1
            self.blog.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Like by {self.user} on {self.blog.title}'

# Create your models here.
