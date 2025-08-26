from django.urls import path
from .views import home_page,contact_page,about_page,single_blog_page,category_page

urlpatterns = [
    path('', home_page, name='home-page'),
    path('about/', about_page, name='about-page'),
    path('contact/', contact_page, name='contact-page'),
    path('single-blog/', single_blog_page, name='single-blog-page'),
    path('category/', category_page, name='category-page'),
]