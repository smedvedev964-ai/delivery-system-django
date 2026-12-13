from django import forms

from .models import Restaurant, Category, Product

class RestaurantForm(forms.ModelForm):

    def clean_delivery_fee(self):
        fee = self.cleaned_data['delivery_fee']
        if fee < 0:
            raise forms.ValidationError('Стоимость доставки не может быть отрицательной.')
        return fee

    class Meta:
        model = Restaurant
        fields = ['name',
            'slug',
            'description',
            'cuisine',
            'address',
            'image_url',
            'delivery_fee',
            'is_active']

class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['name','description']

class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = ['restaurant',
            'category',
            'name',
            'description',
            'price',
            'image_url',
            'is_active']

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise forms.ValidationError('Цена должна быть больше нуля.')
        return price
