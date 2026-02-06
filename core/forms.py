from django import forms
from .models import BlogModel


class BlogForm(forms.ModelForm):

    class Meta:
        model=BlogModel
        fields=['title','writer','content']
        # we exclude date of post and last updates because they are auto updated
