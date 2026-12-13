from django import forms


class CheckoutForm(forms.Form):
    delivery_address = forms.CharField(
        label='Адрес доставки', max_length=250,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Улица, дом, квартира',
        }),
    )
    comment = forms.CharField(
        label='Комментарий', required=False, max_length=1000,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
    )

    def clean_delivery_address(self):
        address = self.cleaned_data['delivery_address'].strip()
        if len(address) < 8:
            raise forms.ValidationError('Укажите полный адрес доставки (не менее 8 символов).')
        return address
