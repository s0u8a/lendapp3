
from django.contrib import admin

from .models import Equipment, Category, Loan


# カテゴリの管理画面
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


# 備品の管理画面
@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "location",
        "category",
        "status",
    )


# 貸出履歴の管理画面
@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        "equipment",
        "borrower",
        "borrowed_at",
        "due_date",
        "returned_at",
    )
