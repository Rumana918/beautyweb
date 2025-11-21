from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from . forms import CustomerSignFrm, CustomerLoginFrm
from . models import Product, CartItem

# Create your views here.
def home(request):
    allProd=Product.objects.all()
    return render(request,'PureAura/home.html', {'allProd':allProd})

def about(request):
    return render(request,'PureAura/about.html')

def contact(request):
    return render(request,'PureAura/contact.html')

def brand(request):
    return render(request,'PureAura/brand.html')

def signup(request):
    if request.method == 'POST':
        form = CustomerSignFrm(data=request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Your Sign up is completed Succesfully')
            except Exception as e:
                messages.success(request, 'Your Sign up is not completed Succesfully')  
    else:
        form=CustomerSignFrm()
    context={'form':form}
    return render(request, 'PureAura/signup.html', context)

def siginIn(request):
    if request.POST:
        form=CustomerLoginFrm(request=request, data=request.POST)
        if form.is_valid():
            uname=form.cleaned_data['username']
            upass=form.cleaned_data['password']
            user=authenticate(username=uname, password=upass)
            if user is not None:
                login(request, user)
                return redirect('/')
    else:
        form=CustomerLoginFrm()
    context={'form':form}
    return render(request,'PureAura/login.html', context)


def signOut(request):
    logout(request)
    return redirect('/signin')

def add_to_cart(request, product_id):
	if request.user.is_authenticated:
		product = Product.objects.get(id=product_id)
		cart_item, created = CartItem.objects.get_or_create(product=product, 
                                                        user=request.user)
		cart_item.quantity += 1
		cart_item.save()
		return redirect('/cart')
	else:
		return redirect('/signin')

def view_cart(request):
	if request.user.is_authenticated:
		cart_items = CartItem.objects.filter(user=request.user)
		total_price = sum(int(item.product.price) * item.quantity for item in cart_items)
		total_price=int(total_price)
		return render(request, 'PureAura/cart.html', {'cart_items': cart_items, 'total_price': total_price})
	else:
		return redirect('/login')
     
def remove_cart(request,id):
    if request.user.is_authenticated:
        cart_item = CartItem.objects.get(id=id, user=request.user)
        cart_item.delete()
        return redirect('/cart')
    else:
        return redirect('/login')
