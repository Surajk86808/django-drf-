from rest_framework import serializers

from .models import Blog, Comment , CommentReply


class CommentReplySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = CommentReply
        fields = '__all__'          

class CommentSerializer(serializers.ModelSerializer):
    replies = CommentReplySerializer(many=True , read_only=True)
    class Meta:
        model = Comment
        fields = '__all__'
        
        
class BlogSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True , read_only=True)
    class Meta:
        model = Blog
        fields = '__all__'      
        
        
