
from django.urls import path
from tracker.views import index,deletetransaction,registeration,login_page,logout_page

urlpatterns = [
    path('', index,name='index'),
    path('register/',registeration,name = 'registeration'),
    path('login/',login_page,name = "login_page"),
    path('logout/',logout_page, name = "logout"),
    path('delete-transaction/<uuid>',deletetransaction,name='deletetransaction')
]