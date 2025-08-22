from django import forms
from .models import Employee   # ✅ correct spelling

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = "__all__"
