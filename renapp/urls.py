from django.urls import path
from renapp import views

urlpatterns = [
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('contacts/',views.contacts,name='my_contacts')
]