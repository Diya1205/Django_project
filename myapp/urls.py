"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    # path('home/', views.home, name='home'),
    # path('python/', views.python, name='python'),
     # user url
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('properties/', views.properties, name='properties'),
    path('agents/', views.agents, name='agents'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('forget_password/', views.forget_password, name='forget_password'),
    path('verify_otp/', views.verify_otp, name='verify_otp'),
    path('reset_password/', views.reset_password, name='reset_password'),
    path('cpassword/', views.cpassword, name='cpassword'),
    path('uprofile/', views.uprofile, name='uprofile'),
    # leaser url
    path('lheader/', views.lheader, name='lheader'),
    path('lindex/', views.lindex, name='lindex'),
    path('scpassword/', views.scpassword, name='scpassword'),
    path('suprofile/', views.suprofile, name='suprofile'),
    path('add/', views.add, name='add'),
    path('view/', views.view, name='view'),
    path('edit/<int:pk>/', views.edit, name='edit'),
    path('delete/<int:pk>/', views.delete, name='delete'),

    #user url
    path('wishlist/', views.wishlist, name='wishlist'),
    path('addwish/<int:pk>/', views.addwish, name='addwish'),
    path('removewish/<int:pk>/', views.removewish, name='removewish'),
    path('cart/', views.cart, name='cart'),
    path('addcart/<int:pk>/', views.addcart, name='addcart'),
    path('deletecart/<int:pk>/', views.deletecart, name='deletecart'),
    path('success/', views.success, name='success'),

]

