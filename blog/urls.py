from django.urls import path
from blog.views import index, about, contact, gallery, milk, service, detail
urlpatterns = [
    path('',index,name='index'),
    path('about',about,name='about'),
    path('contact',contact,name='contact'),
    path('gallery',gallery,name='gallery'),
    path('product',milk,name='product'),
    path('service',service,name='service'),
    path('detail/<int:id>/', detail, name='detail'),

]