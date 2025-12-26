from django.db import models

# Create your models here.
class Blog(models.Model):
    blog_title = models.CharField(max_length=200)
    blog_body = models.TextField()
    
    def __str__(self):
        return self.blog_title
    
    
class Comment(models.Model):
    blog = models.ForeignKey(Blog,on_delete=models.CASCADE,related_name='comments') 
    comment_text = models.TextField()
    
    def __str__(self):
        return self.comment_text[:50]  # Return first 50 characters of the comment
    
class CommentReply(models.Model):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='replies')
    reply_text = models.TextField()
    
    def __str__(self):
        return self.reply_text[:50]  # Return first 50 characters of the reply    