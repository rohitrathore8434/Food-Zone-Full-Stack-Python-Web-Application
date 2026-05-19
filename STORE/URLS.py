from django.urls import path
from STORE import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path("",views.home,name="home"),
    path("home/",views.home,name="home"),
    path("home2/",views.home2,name="home2"),

    path("register_user/",views.register_user,name="register_user"),
    path("set_password/",views.set_password,name="set_password"),
    path("login_user",views.login_user,name="login_user"),
    path("logout_user",views.logout,name="logout"),

     path("forgotpass",views.forgotpass,name="forgotpass"),
     path("vrotp",views.vrotp,name="vrotp"),
     path("changepass",views.changepass,name="changepass"),

    path("search",views.searchx,name="search"),
# path("rating_data",views.rating_data,name="rating_data"),


 
    path("base",views.base,name="base"),
    path("base2",views.base2,name="base2"),

    path("food",views.foodx,name="food"),
    path("sweets",views.sweetx,name="sweets"),
    path("drinks",views.drinkx,name="drinks"),

    path("cart",views.cart,name="cart"),
   path("add_to_cart/<str:item_type>/<int:ids>/",views.add_to_cart,  name="add_to_cart"),
    path("remove_cart/<str:count_id>/",views.remove_cart,name="remove_cart"),
    
    
    
]


if settings.DEBUG:
    urlpatterns +=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)








