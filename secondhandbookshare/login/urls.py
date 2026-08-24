from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('register/', views.customerRegistrationForm, name='customerRegistrationForm'),
    path('register/submit/', views.customerRegistration, name='customerRegistration'),
    path('login/', views.loginView, name='loginView'),
    path('home/', views.customerHome, name='customerHome'),
    path('logout/', views.logoutView, name='logoutView'),
    path('add-book/', views.addBook, name='addBook'),
    path('cart/', views.viewCart, name='viewCart'),
path('add-to-cart/<int:book_id>/', views.addToCart, name='addToCart'),
path('remove-from-cart/<int:book_id>/', views.removeFromCart, name='removeFromCart'),

]