
from django import forms

from .models import Equipment, Category


# 備品登録・編集フォーム
class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ["name", "location", "category"]


# カテゴリ登録・編集フォーム
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]
