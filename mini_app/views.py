from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from mini_app.models import *
# Create your views here.


def registerPage(req):
    if req.method == 'POST':
        username = req.POST.get('username')
        full_name = req.POST.get('full_name')
        role = req.POST.get('role')
        email = req.POST.get('email')
        password = req.POST.get('password')
        password2 = req.POST.get('password2')

        user_exits = CustomUser.objects.filter(username = username).exists()
        if user_exits:
            messages.warning(req,'username already exits')
            return redirect('registerPage')
        
        if password == password2:
            CustomUser.objects.create_user(
                username= username,
                full_name = full_name,
                role = role,
                email= email,
                password=password
            )
            messages.success(req, 'Account Created Successfully')
            return redirect('loginPage')
        else:
            messages.warning(req,'Password Does Not Match')
            return redirect('registerPage')
    return render(req,'register.html')


def loginPage(req):
    if req.method == 'POST':
        username = req.POST.get('username')
        password = req.POST.get('password')

        user = authenticate(req, username=username, password = password)
        if user:
            login(req, user)
            messages.success(req, 'Login Successfully')
            return redirect('homePage')
        else:
            messages.warning(req, 'Invalid Indicator')
            return redirect('loginPage')
    return render(req,'login.html')


def logoutPage(req):
    logout(req)
    messages.success(req, 'Log Out successfully')
    return redirect('loginPage')


def homePage(req):
    return render(req,'home.html')


def category_list(req):
    c_data = Category.objects.all()

    context = {
        'c_data' : c_data
    }
    return render(req,'category_list.html',context)

def category_add(req):
    if req.method == 'POST':
        category_name = req.POST.get('category_name')

        Category.objects.create(
            category_name = category_name,
        )
        return redirect('category_list')
    return render(req,'category_add.html')


def book_list(req):
    b_data = Book.objects.all()
    context = {
        'b_data' : b_data
    }
    return render(req,'book_list.html',context)


def book_add(req):
    book_data = Book.objects.all()
    category_data = Category.objects.all()

    if req.method == 'POST':
        book_name = req.POST.get('book_name')
        price = req.POST.get('price')
        category = req.POST.get('category')
        print(req.POST)
        print(category)
        category_id = Category.objects.get(id = category )

        Book.objects.create(
            category = category_id,
            book_name = book_name,
            price = price,
        )
        return redirect('book_list')
    
    context = {
        'book_data' : book_data,
        'category_data' : category_data,
    }


    return render(req,'book_add.html',context)


def orderList(req):
    or_list = Order.objects.all()
    context = {
        'or_list' : or_list
    }
    return render(req,'orderList.html',context)


def order_add(req):
    or_data = Book.objects.all()
    or_data2 = Order.objects.all()
    if req.method == 'POST':
        quantity = req.POST.get('quantity')
        total_price = req.POST.get('total_price')
        book = req.POST.get('book')
        book_type = Book.objects.get(id = book)

        Order.objects.create(
            quantity = quantity,
            total_price = total_price,
            book = book_type,
        )
        return redirect('orderList')
    context = {
        'or_data' : or_data,
        'or_data2' : or_data2,
    }
    return render(req,'order_add.html',context)



