from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='builder/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('demo/', views.demo_view, name='demo'),  # demo page
    path('contact-submit/', views.contact_submit_view, name='contact_submit'),
    path('profile/', views.profile_view, name='profile'),
    path('contact_submit/', views.contact_submit_view, name='contact_submit'),
    path('accounts/', include('allauth.urls')),
    
]
