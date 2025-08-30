from django.shortcuts import render,redirect
from . models import *
import random
import requests
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.http import JsonResponse,HttpResponse
import json
import razorpay
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password

# from .decorators import user_required, leaser_required

# Create your views here.

# def home(request):
#     return render(request,'home.html')

# def python(request):
#     return render(request,'python.html')

# @user_required
def index(request):
    try:
        user = User.objects.get(email=request.session['email'])
        cart = Cart.objects.filter(user=user, status=True).values_list('product__id', flat=True)
        wishlist = Wishlist.objects.filter(user=user, status=True).values_list('product__id', flat=True)
    except:
        cart = []
        wishlist = []

    product = Product.objects.all()
    return render(request, 'index.html', {'product': product, 'cart': cart, 'wishlist': wishlist})


# @user_required
def about(request):
    return render(request,'about.html')
# @user_required
def properties(request):
    return render(request,'properties.html')
# @user_required
def agents(request):
    return render(request,'agents.html')
# @user_required
def blog(request):
    return render(request,'blog.html')
# @user_required
def contact(request):
    return render(request,'contact.html')


def signup(request):

    if request.method =='POST':
        try:
            user = User.objects.get(email=request.POST['email'])
            msg = 'User already exists'
            return render(request,'signup.html',{'msg' : msg})
        except:
            if request.POST['password'] == request.POST['cpassword']:
                User.objects.create(
                    name = request.POST['name'],
                    email = request.POST['email'],
                    password = request.POST['password'],
                    mobile = request.POST['mobile'],
                    profile = request.FILES['profile'],
                    usertype = request.POST['usertype']
                    
                )
                msg = 'Signup Successfully!!!!'
                return render(request,'login.html',{'msg':msg})
            
            else:
                msg = 'Password & confirm password doesnot matched'
                return render(request,'signup.html',{'msg':msg})
    else:
        return render(request,'signup.html')
def login(request):
    if request.method =="POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            if user.password==request.POST['password']:
                request.session['email']=user.email
                request.session['profile']=user.profile.url

                if user.usertype=="customer":
                    return redirect('index')
                
                else:
                    return redirect('lindex')
            else:
                msg = 'Password doesnot matched!!!'
                return render(request,'login.html',{'msg':msg})
        except Exception as e:
            print("**********************",e)
            msg ="User not Exists!!"
            return render(request,'login.html',{'msg':msg})
    else:
        return render(request,'login.html')

def logout(request):
    del request.session['email']
    return redirect('login')

def forget_password(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            otp = random.randint(1001, 9999)
            subject = 'OTP FOR forgot-password'
            message = 'Hi ' + user.name + ', your OTP is: ' + str(otp)
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [user.email]

            send_mail(subject, message, email_from, recipient_list)

            request.session['email'] = user.email
            request.session['otp'] = otp
            return render(request, 'otp.html')

        except Exception as e:
            print("ERROR in forget_password:", e)  # <---- DEBUG
            msg = "Something went wrong!"
            return render(request, 'forget_password.html', {'msg': msg})

    return render(request, 'forget_password.html')

def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST['otp']
        session_otp = str(request.session.get('otp'))

        if entered_otp == session_otp:
            return render(request, 'reset_password.html')
        else:
            msg = "Invalid OTP! Please try again."
            return render(request, 'otp.html', {'msg': msg})
    else:
        return redirect('forget_password')

from django.contrib.auth.hashers import make_password

def reset_password(request):
    if request.method == "POST":
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if new_password != confirm_password:
            msg = "Passwords do not match!"
            return render(request, 'reset_password.html', {"msg": msg})

        email = request.session.get('email')
        try:
            user = User.objects.get(email=email)
            user.password = new_password  
            user.save()

            msg = "Password updated successfully. Please login with your new password."
            return render(request, 'login.html', {"msg": msg})

        except User.DoesNotExist:
            msg = "User not found."
            return render(request, 'reset_password.html', {"msg": msg})

    return render(request, 'reset_password.html')

# @user_required
def cpassword(request): 
    user = User.objects.get(email=request.session['email'])
    if request.method=="POST":
        
        if user.password == request.POST['opassword']:
            if request.POST['npassword']==request.POST['cnpassword']:
                user.password = request.POST['npassword']
                user.save()
                return redirect('logout')
            else:
                msg = "New Password and Confirm New password does not match!!"
                if user.usertype=="customer":
                    return render(request,'cpassword.html',{'msg':msg})
                else:
                    return render(request,'scpassword.html',{'msg':msg})
        else:
            msg = "Old Passoword Does Not Match!!"
            if user.usertype=="customer":
                    return render(request,'cpassword.html',{'msg':msg})
            else:
                return render(request,'scpassword.html',{'msg':msg})
    else:
        if user.usertype=="customer":
            return render(request,'cpassword.html')
        else:
            return render(request,'scpassword.html')
# @user_required        
def scpassword(request):
    return render (request,'scpassword.html')    
# @user_required  
def uprofile(request):
    user = User.objects.get(email=request.session['email'])

    if request.method == "POST":
        user.name = request.POST['name']
        user.mobile = request.POST['mobile']

        try:
            user.profile = request.FILES['profile']
            user.save()
            request.session['profile'] = user.profile.url
        except:
            pass

        user.save()
        if user.usertype=="customer":
            return redirect('index')
        else:
            return redirect('lindex')
    else:
        if user.usertype=="customer":
            return render(request,'uprofile.html',{'user':user})      
        else:
            return render(request,'suprofile.html',{'user':user})

# @leaser_required        
def suprofile(request):
    return render(request,'suprofile.html')

# @leaser_required   
def lheader(request):
    return render(request,'lheader.html')              

# @leaser_required
def lindex(request):
    return render(request,'lindex.html') 

# @leaser_required
def add(request):
    if request.method=="POST":
        user = User.objects.get(email=request.session['email'])
        try:
            Product.objects.create(
                user=user,
                stype1 = request.POST['stype1'],
                stype2 = request.POST['stype2'],
                pname = request.POST['pname'],
                price = request.POST['price'],
                area = request.POST['area'],
                location = request.POST['location'],
                pimage = request.FILES['pimage']
            )
            msg = "Property Added Succesfully!!"
            return render(request,'view.html',{'msg':msg})
        except Exception as e:
            print("**************",e)
            return redirect('lindex')
    else:
        return render(request,'add.html')

# @leaser_required    
def view(request):
    user = User.objects.get(email=request.session['email'])
    product = Product.objects.filter(user=user)
    return render(request,'view.html',{'product':product})

# @leaser_required
def edit(request,pk):
    user = User.objects.get(email=request.session['email'])
    product = Product.objects.get(pk=pk)

    if request.method=="POST":
        
        product.pname = request.POST['pname']
        product.price = request.POST['price']
        product.location = request.POST['location']
        product.area = request.POST['area']
        product.stype1 = request.POST['stype1']
        product.stype2 = request.POST['stype2']

        

        try:
            print("*************************try!!!")
            product.pimage = request.FILES['pimage']
            product.save()
            print("********************wowowowow")

        except:
            pass
        product.save()
        return redirect('lindex')

    else:
        return render(request,'edit.html',{'product':product})

# @leaser_required
def delete(request,pk):
    user = User.objects.get(email=request.session['email'])
    product = Product.objects.get(pk=pk)

    product.delete()
    # product.save()

    return redirect('view')

# @user_required
def addwish(request, pk):
    try:
        user = User.objects.get(email=request.session['email'])
        product = Product.objects.get(pk=pk)

        # Check if already in wishlist
        try:
            wishlist = Wishlist.objects.get(user=user, product=product)
            wishlist.status = True  # Reactivate if previously removed
            wishlist.save()
        except Wishlist.DoesNotExist:
            Wishlist.objects.create(user=user, product=product, status=True)

        return redirect('wishlist')  # Or 'wishlist' if you want

    except Exception as e:
        print("ERROR in addwish:", e)
        return redirect('login')

# @user_required   
def wishlist(request):
    try:
        user = User.objects.get(email=request.session['email'])
        wishlist = Wishlist.objects.filter(user=user, status=True)
        return render(request, 'wishlist.html', {'wishlist': wishlist})
    except:
        return redirect('login')
# @user_required
def removewish(request, pk):
    try:
        user = User.objects.get(email=request.session['email'])
        wishlist = Wishlist.objects.get(user=user, product_id=pk, status=True)
        wishlist.status = False
        wishlist.save()
        return redirect('wishlist')  # Or 'wishlist'
    except Exception as e:
        print("Error while removing wishlist item:", e)
        return redirect('index')
# @user_required    
def addcart(request, pk):
    try:
        user = User.objects.get(email=request.session['email'])
        product = Product.objects.get(pk=pk)

        # Check if already in cart
        try:
            cart = Cart.objects.get(user=user, product=product)
            cart.status = True  # Reactivate if previously removed
            cart.save()
        except Cart.DoesNotExist:
            Cart.objects.create(
                user=user,
                product=product,
                total=product.price,
                status=True
            )

        return redirect('cart')  
    except Exception as e:
        print("ERROR in addcart:", e)
        return redirect('login')
# @user_required
def cart(request):
    try:
        user = User.objects.get(email=request.session['email'])
        cart = Cart.objects.filter(user=user, status=True)
        net = sum(i.total for i in cart)

        # Razorpay client setup
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        payment = client.order.create({
            'amount': net * 100,  # amount in paise
            'currency': 'INR',
            'payment_capture': 1
        })

        context = {
            'cart': cart,
            'net': net,
            'context': {  #  nested context for Razorpay details
                'payment': payment,
                'razorpay_key_id': settings.RAZORPAY_KEY_ID
            }
        }

        return render(request, 'cart.html', context)

    except:
        return redirect('login')

# @user_required
def deletecart(request, pk):
    try:
        user = User.objects.get(email=request.session['email'])
        cart = Cart.objects.get(user=user, product_id=pk, status=True)
        cart.status = False
        cart.save()
        return redirect('cart')  
    except Exception as e:
        print("ERROR in deletecart:", e)
        return redirect('index')

def success(request):
    return render(request, 'success.html')
