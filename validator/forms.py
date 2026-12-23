
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CSVUploadForm(forms.Form):

    file = forms.FileField(label="Choose CSV File")

    def clean_file(self):
        uploaded_file = self.cleaned_data['file']

        if not uploaded_file.name.lower().endswith('.csv'):
            raise forms.ValidationError(
                "Please upload only CSV files."
            )

        if uploaded_file.size == 0:
            raise forms.ValidationError(
                "The selected file is empty."
            )

        if uploaded_file.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "File size must be below 5 MB."
            )

        return uploaded_file


class RegistrationForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={'placeholder': 'Enter your email'}
        )
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data['email']

        if commit:
            user.save()

        return user
