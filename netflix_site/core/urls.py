from django.urls import path, include
import views
urlpatterns = [
    path('', views.index, name='index'),
    #get login page
    path('login/', views.login_view, name='login'),
    # get signup page
    path('signup/', views.signup_view, name='signup'),
]