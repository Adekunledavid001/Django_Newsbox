from django import forms
from .models import Reply, Blog, Category, Author


class ReplyForm(forms.ModelForm):
    class Meta:
        model = Reply
        fields = ["name","email","website","message"]
        widgets = {
        "name": forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Name",
            "required": True,
        }),
        "email": forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Email",
            "required": True,
        }),
        "website": forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Website",
            "required": True
        }),
        "message": forms.Textarea(attrs={
            "class": "form-control",
            "placeholder": "Messsge",
            "rows": 8,

        })
        }


class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = [ "category","title", "content", "image" ]

        widgets = {
                "category": forms.Select(attrs={
                    "class": "form-control",
                    "id": "category-select",
                }),
                "title": forms.TextInput(attrs={
                    "class": "form-control",
                    "placeholder": "Enter blog title",
                    "required": True,
                }),
                "content": forms.Textarea(attrs={
                    "class": "form-control",
                    "placeholder": "Write your blog content here...",
                    "rows": 5,
                    "required": True,
                }),
                # "author": forms.TextInput(attrs={
                #     "class": "form-control",
                #     "placeholder": "Enter Author's name",
                #     "required": True
                # }),
                
                'image': forms.ClearableFileInput(attrs={
                    'class': 'form-control-file', 
                    # 'accept': 'image/*'
                }),

                # "email": forms.EmailInput(attrs={
                #     "class": "form-control",
                #     "placeholder": 'your@email.com',
                #     "required": True
                # }),
            }
        


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]


class AuthorForm(forms.ModelForm):
   class Meta:
        model = Author
        fields = ["first_name","last_name","bio"]
        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "First Name",
                "required": True
            }),
            "last_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Last Name",
                "required": True,
            }),
            "bio": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "your bio",
                "required": True,
            }),
        }







# New Authentication
