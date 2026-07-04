from django.urls import path
from mini_app.views import *

urlpatterns = [
    path('',registerPage,name='registerPage'),
    path('loginPage/',loginPage,name='loginPage'),
    path('homePage/',homePage,name='homePage'),
    path('logoutPage/',logoutPage,name='logoutPage'),
    

    path('category_list/',category_list,name='category_list'),
    path('category_add/',category_add, name='category_add'),

    path('book_add/',book_add, name='book_add'),
    path('book_list/',book_list , name='book_list'),

    path('orderList/',orderList,name='orderList'),
    path('order_add/',order_add,name='order_add'),

]
