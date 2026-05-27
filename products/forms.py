from django import forms
from .models import Review, Order


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['author', 'rating', 'text']
        widgets = {
            'author': forms.TextInput(attrs={'placeholder': 'Ваше имя'}),
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
            'text': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Ваш отзыв'}),
        }


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'email', 'phone', 'address', 'comment']
        widgets = {
            'customer_name': forms.TextInput(attrs={'placeholder': 'Фамилия и имя'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+7 999 123-45-67'}),
            'address': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Город, улица, дом, квартира'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Комментарий к заказу, если нужен'}),
        }
