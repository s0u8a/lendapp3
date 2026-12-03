
from django.urls import path

from . import views

app_name = "equipment"

urlpatterns = [
    path("", views.equipment_list, name="list"),
    path("new/", views.equipment_create, name="create"),
    path("<int:pk>/edit/", views.equipment_update, name="update"),
    path("<int:pk>/delete/", views.equipment_delete, name="delete"),
    path("<int:pk>/lend/", views.equipment_lend, name="lend"),
    path("<int:pk>/return/", views.equipment_return, name="return"),

    # 自分の貸出画面
    path("my/", views.my_loans, name="my_loans"),

    # 自分の貸出履歴から返却
    path("my/<int:pk>/return/", views.my_loan_return, name="loan_return"),

    # 備品ごとの貸出履歴
    path("<int:pk>/history/", views.equipment_history, name="history"),

    # カテゴリ一覧
    path("categories/", views.category_list, name="category_list"),

    # カテゴリ登録
    path("categories/new/", views.category_create, name="category_create"),

    # カテゴリ編集
    path("categories/<int:pk>/edit/", views.category_update, name="category_update"),

    # カテゴリ削除
    path("categories/<int:pk>/delete/", views.category_delete, name="category_delete"),
]
