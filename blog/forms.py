from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'author', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Give your post a title'}),
            'author': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'content': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Write your story...'}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'body']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'body': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write a thoughtful comment...'}),
        }
