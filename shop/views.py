from django.shortcuts import render, redirect
from .models import Product, Blog
from django.db.models import Q
from .models import ContactMessage
from django.contrib.auth.forms import UserCreationForm

def home(request):

    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query)
        )
    else:
        products = Product.objects.all()

    return render(request,'index.html',{
        'products':products
    })
def blog(request):
    blogs = Blog.objects.all()
    return render(request, 'blog.html', {'blogs': blogs})
def blog_detail(request, id):
    blog = Blog.objects.get(id=id)
    return render(request, 'blog_detail.html', {'blog': blog})


def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'product_detail.html', {'product': product})

def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

    return render(request,"contact.html")

def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("/accounts/login/")

    else:
        form = UserCreationForm()

    return render(request,"register.html",{"form":form})

def shop(request):
    products = Product.objects.all()
    return render(request, "shop.html", {"products": products})


def about(request):
    return render(request, "about.html")