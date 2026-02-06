"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from instructorapp import views as instructorView
from studentapp import views as StudentView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register',instructorView.InstructorCreateView.as_view(),name='register'),
    path('',StudentView.StudentHome.as_view(),name='student_home'),
    path('details/<int:id>',StudentView.CourseDetail.as_view(),name='course'),
    path('stdunt/register',StudentView.StudentRegister.as_view(),name="student_register"),
    path('login',StudentView.StudentLogin.as_view(),name='student_login'),
    path('cart/<int:id>',StudentView.AddToCart.as_view(),name="cart"),
    path('cart/delete/<int:id>',StudentView.CartDelete.as_view(),name='delete_cart'),
    path('cart/order',StudentView.checkOutView.as_view(),name='order'),
    path('cart/confirm',StudentView.PaymentConfirm.as_view(),name='order-confirm'),
    path('mycourses',StudentView.MyCourses.as_view(),name='mycourses'),
    path('coursedetail',StudentView.MyCourses.as_view(),name='mycourses'),
    path('lesson',StudentView.LessonView.as_view(),name='lesson'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    

