from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from login.models import Book, Customer, Cart
from django.shortcuts import get_object_or_404

def welcome(request):
    books = Book.objects.all()
    return render(request, 'welcome.html', {'books': books})


def customerRegistrationForm(request):
    return render(request, 'register.html')


def customerRegistration(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        name = request.POST.get('name')
        phone = request.POST.get('phone')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('customerRegistrationForm')

        # create the auth User
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        # create the linked Customer profile
        customer = Customer(user=user, name=name, phone=phone, email=email)
        customer.save()

        # create an empty cart for this customer
        Cart.objects.create(customer=customer)

        messages.success(request, 'Registration successful. Please login.')
        return redirect('loginView')

    return redirect('customerRegistrationForm')


def loginView(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('customerHome')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('loginView')

    return render(request, 'login.html')


@login_required
def customerHome(request):
    customer = Customer.objects.get(user=request.user)
    books = Book.objects.all()
    return render(request, 'customerHome.html', {'customer': customer, 'books': books})


def logoutView(request):
    logout(request)
    return redirect('welcome')
@login_required
def addBook(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        edition = request.POST.get('edition')
        image = request.FILES.get('image')

        Book.objects.create(title=title, Author=author, Price=price, Edition=edition, image=image)
        messages.success(request, 'Book added successfully')
        return redirect('customerHome')

    return render(request, 'addBook.html')


@login_required
def addToCart(request, book_id):
    customer = Customer.objects.get(user=request.user)
    cart, created = Cart.objects.get_or_create(customer=customer)
    book = get_object_or_404(Book, id=book_id)
    cart.books.add(book)
    messages.success(request, f'"{book.title}" added to cart')
    return redirect('customerHome')


@login_required
def viewCart(request):
    customer = Customer.objects.get(user=request.user)
    cart, created = Cart.objects.get_or_create(customer=customer)
    return render(request, 'cart.html', {'cart': cart})


@login_required
def removeFromCart(request, book_id):
    customer = Customer.objects.get(user=request.user)
    cart = Cart.objects.get(customer=customer)
    book = get_object_or_404(Book, id=book_id)
    cart.books.remove(book)
    messages.success(request, 'Removed from cart')
    return redirect('viewCart')