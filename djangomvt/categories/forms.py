from django import forms
from .models import Category
from tinymce.widgets import TinyMCE


class CategoryForm(forms.ModelForm):
    description = forms.CharField(
        widget=TinyMCE(
            attrs={
                "cols": 80,
                "rows": 10,
            }
        ),
        label="Опис категорії"
    )

    class Meta:
        model = Category
        fields = [
            "name",
            "description",
            "image",
            "is_active",
        ]

        labels = {
            "name": "Назва категорії",
            "image": "Зображення",
            "is_active": "Активна",
        }