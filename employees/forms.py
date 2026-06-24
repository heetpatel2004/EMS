from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):
    """
    Employee form with fields in the requested sequential order:
    Surname, Name, City, Mobile Number, Date of Joining, 
    Profile Photo, Employee ID, Basic Salary
    """
    class Meta:
        model = Employee
        fields = [
            'surname', 'name', 'city', 'mobile_number',
            'date_of_joining', 'profile_photo', 'employee_id',
            'basic_salary', 'email', 'is_active',
        ]
        widgets = {
            'surname': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter surname'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter first name'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter city'
            }),
            'mobile_number': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter mobile number'
            }),
            'date_of_joining': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date'
            }),
            'profile_photo': forms.ClearableFileInput(attrs={
                'class': 'form-file',
                'accept': 'image/*'
            }),
            'employee_id': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g., EMP001'
            }),
            'basic_salary': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter basic salary',
                'step': '0.01'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter email (optional)'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-checkbox'
            }),
        }

    def clean_mobile_number(self):
        mobile = self.cleaned_data.get('mobile_number', '')
        # Remove spaces and dashes
        mobile = mobile.replace(' ', '').replace('-', '')
        if not mobile.replace('+', '').isdigit():
            raise forms.ValidationError('Please enter a valid mobile number.')
        return mobile

    def clean_basic_salary(self):
        salary = self.cleaned_data.get('basic_salary')
        if salary and salary <= 0:
            raise forms.ValidationError('Salary must be a positive amount.')
        return salary


class EmployeeSearchForm(forms.Form):
    """Form for searching and filtering employees."""
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-input search-input',
            'placeholder': 'Search by name, ID, or city...',
        })
    )
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'All Status'), ('active', 'Active'), ('inactive', 'Inactive')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
