from django.shortcuts import render
from blog.models import Carousel, About, Cream, Best, Milk, Mijoz, Most
# Create your views here.
def index(request):
    title='home'
    carousel=Carousel.objects.all()
    about=About.objects.all().first()
    cream=Cream.objects.all().first()
    best=Best.objects.all()
    milk=Milk.objects.all()
    client=Mijoz.objects.all()
    most=Most.objects.all()
    malumotlar={
        'title':title,
        'carousel':carousel,
        'about':about,
        'cream':cream,
        'best':best,
        'milk':milk,
        'client':client,
        'most':most
    }
    return render(request,'index.html',context=malumotlar)
def about(request):
    title='about'
    return render(request,'about.html',context={'title':title})
def contact(request):
    title='contact'
    return render(request,'contact.html',context={'title':title})
def gallery(request):
    title='gallery'

    return render(request,'gallery.html',context={'title':title})
def milk(request):
    title='product'
    milk=Milk.objects.all()
    malumot={
        'title':title,
        'milk':milk,
    }
    return render(request,'product.html',context={'title':title})
def detail(request):
    title='detail'
    milk=Milk.objects.get(id=id)
    return render(request,'detail.html', context={'title':title,'m':milk})
def service(request):
    title='services'
    return render(request,'service.html',context={'title':title})