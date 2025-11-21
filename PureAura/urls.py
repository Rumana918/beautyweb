from django.urls import path
from . import views

urlpatterns=[
    path('', views.home, name='hmpage'),
    path('about', views.about, name='abpage'),
    path('contact', views.contact, name='ctpage'),
    path('brand', views.brand, name='brpage'),
    path('signup', views.signup, name='signpage'),
    path('signup', views.signup, name='signpage'),
    path('signin', views.siginIn, name='logpage'),
    path('signout', views.signOut, name='loutpage'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart', views.view_cart, name='view_cart'),
    path('remove/<int:id>', views.remove_cart, name='remove_cart'),
]