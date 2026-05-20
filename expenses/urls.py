from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_expense,
         name='add_expense'),

    path('edit/<int:id>/',
         views.edit_expense,
         name='edit_expense'),

    path('delete/<int:id>/',
         views.delete_expense,
         name='delete_expense'),

    path('register/',
         views.register_view,
         name='register'),

    path('login/',
         views.login_view,
         name='login'),

    path('logout/',
         views.logout_view,
         name='logout'),
]