from django import forms

from student_app.models import student_manage


class studentform(forms.ModelForm):
    class Meta:
        model = student_manage
        fields ="__all__"