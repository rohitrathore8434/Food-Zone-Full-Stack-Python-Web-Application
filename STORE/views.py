from django.shortcuts import render,redirect
from STORE.models import *
from django.conf import settings
import random
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages

# Create your views here.

def base(request):
    return render(request,"base.html")


def base2(request):
    return render(request,"base2.html")


def register_user(request):
    if request.method=="POST":
        full_namex=request.POST.get("name")
        emailx=request.POST.get("email")
        savex=REGISTERX(full_name=full_namex,email=emailx)
        emy={"em":emailx}
        savex.save()


        return render(request,"SET_PASSWORD.html",emy)
    return render(request,"REGISTER.html")

def set_password(request):
    # user_idx=request.session.get("user_id")
    # if not user_idx:
    #      return redirect("/login_user")    
    if request.method=="POST":
        set_pass=request.POST.get("set_password")
        em=request.POST.get("email")
        m=REGISTERX.objects.get(email=em)
        # m.password=set_pass
        m.password = make_password(set_pass)
        m.save() 
        return redirect("/home")
    return render(request,"SET_PASSWORD.html")

def login_user(request):
    if request.method=="POST":
        emailx=request.POST.get("email")
        passwordx=request.POST.get("password")
        # print(emailx,passwordx)
        try:
            # user=REGISTERX.objects.get(email=emailx,password=passwordx)
            user=REGISTERX.objects.get(email=emailx)
            if check_password(passwordx, user.password):

                request.session["user_id"]=user.id
                nn= request.session["user_email"]=user.email
                nn= request.session["user_name"]=user.full_name
                fd=all_food.objects.all()
                xx={"userx":nn,"food":fd, "total_items": get_cart_count(request)}
                return render(request,"home.html",xx)
        except REGISTERX.DoesNotExist:
            return render(request,"LOGIN.html")       
    return render(request,"LOGIN.html")

def logout(request):
    request.session.flush()
    return render(request,"home2.html")


def forgotpass(request):
    otpx=random.randint(111111,999999)
    print(otpx)
    if request.method=="POST":
        emailx=request.POST.get("email")
        print(emailx,otpx)
        EmailForm.objects.create(email=emailx,otp=otpx)
        print("yyyyyyyyyyyyyyyyyyyyyy")
        send_mail(
            subject="Your OTP Code is Here",
            message=f"This is your otp for login {otpx}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[emailx],
            fail_silently=False,
        )
        data_email={"em":emailx}
        print("xxx",data_email)
        return render(request,"vrotp.html",data_email)
    return render(request,"forgotpassword.html")  

def vrotp(request):
    if request.method=="POST":
        e=request.POST.get("email")
        o=request.POST.get("otp")
        if EmailForm.objects.filter(email=e,otp=o).exists():
            dataxx={"emm":e}
            return render(request,"changepass.html",dataxx)
        else:
            error={"er":"invalid OTP Please Try Again"}
            return render(request,"forgotpassword.html",error)
    return render(request,"vrotp.html")	


def changepass(request):

    if request.method=="POST":
        changepass=request.POST.get("new_password")
        confirmpass=request.POST.get("confirm_password")
        em=request.POST.get("email")
        print("Emssssss",em)
        if changepass==confirmpass:
            x = REGISTERX.objects.get(email=em)
            # x.password = changepass
            x.password = make_password(changepass)
            x.save()
            return redirect("/login_user")
        else:
            return redirect("/forgotpass")

    return render(request,"changepass.html")	
    



def home(request):
    user_idx=request.session.get("user_id")
    if not user_idx:
         return redirect("/login_user")
    if request.method=="POST":
         name=request.POST.get("name")
         emailx=request.POST.get("email")
         mob_no=request.POST.get("mobile")
         massegex=request.POST.get("massege")
         contect_us.objects.create(name=name,email=emailx,mobile_no=mob_no,massege=massegex)


    fd=all_food.objects.all()
    nn= request.session["user_name"]
    xx={"food":fd,"userx":nn,"total_items": get_cart_count(request)}
    return render(request,"home.html",xx)

def home2(request):
    user_idx=request.session.get("user_id")
    if not user_idx:
         return redirect("/login_user")
    return render(request,"home2.html")



def foodx(request):
    user_idx=request.session.get("user_id")
    if not user_idx:
         return redirect("/login_user")    

    if request.method == "POST":

        imagex = request.FILES.get("image")
        starx = min(int(request.POST.get("rcount")), 5)
        commentx = request.POST.get("comment")

        x = request.session.get("user_email")
        customer = REGISTERX.objects.get(email=x)

        rating_food.objects.create(
            user=customer,
            image=imagex,
            star=starx,
            comment=commentx
        )

    fd = FOODS.objects.all()
    ratings = rating_food.objects.all().order_by('-id')

    nn = request.session["user_name"]

    xx = {
        "food": fd,
        "rate": ratings,
        "userx": nn,
        "total_items": get_cart_count(request)
    }

    return render(request, "food.html", xx)

def sweetx(request):
    user_idx=request.session.get("user_id")
    if not user_idx:
         return redirect("/login_user")
    if request.method == "POST":

        imagex = request.FILES.get("image")
        starx = min(int(request.POST.get("rcount")), 5)
        commentx = request.POST.get("comment")

        # session se user email li
        x = request.session.get("user_email")

        # user object nikala
        customer = REGISTERX.objects.get(email=x)

        # save with user
        rating_sweet.objects.create(
            user=customer,
            image=imagex,
            star=starx,
            comment=commentx,
            
        )

    fd = SWEETS.objects.all()
    ratings = rating_sweet.objects.all().order_by('-id')

    nn = request.session.get("user_name")

    xx = {
        "sweet": fd,
        "rate": ratings,
        "userx": nn,
        "total_items": get_cart_count(request)
    }

    return render(request, "sweets.html", xx)

# def drinkx(request):
#     if request.method == "POST":
#         imagex = request.FILES.get("image")   
#         starx = request.POST.get("rcount")
#         commentx = request.POST.get("comment")
#         rating_drink.objects.create(image=imagex,star=starx,comment=commentx)
#     fd=DRINKS.objects.all()
#     ratings = rating_drink.objects.all()
#     nn= request.session["user_name"]
#     xx={"drink":fd,"rate": ratings,"userx":nn}
#     return render(request,"drinks.html",xx)

def drinkx(request):
    user_idx=request.session.get("user_id")
    if not user_idx:
         return redirect("/login_user")    

    if request.method == "POST":

        imagex = request.FILES.get("image")
        starx = min(int(request.POST.get("rcount")), 5)
        commentx = request.POST.get("comment")

        x = request.session.get("user_email")
        customer = REGISTERX.objects.get(email=x)

        rating_drink.objects.create(
            user=customer,
            image=imagex,
            star=starx,
            comment=commentx
        )

    fd = DRINKS.objects.all()
    ratings = rating_drink.objects.all().order_by('-id')

    nn = request.session.get("user_name")

    xx = {
        "drink": fd,
        "rate": ratings,
        "userx": nn,
        "total_items": get_cart_count(request)
    }

    return render(request, "drinks.html", xx)


def cart(request):
    user_idx=request.session.get("user_id")
    if not user_idx:
         return redirect("/login_user")    

    x = request.session.get("user_email")

    if not x:
        return redirect("/login_user")

    customer = REGISTERX.objects.get(email=x)

    # cart create if not exists
    cart_obj, created = cart_user.objects.get_or_create(userx=customer)

    items = CART.objects.filter(x1=cart_obj)

    total_items = items.count()

    total_price = 0
    for i in items:
        total_price += int(i.price)

    # optional discount
    discount_percent = 5
    discount_amount = (total_price * discount_percent) / 100

    final_amount = total_price - discount_amount + 7

    nn = request.session.get("user_name")

    context = {
        "data": items,
        "userx": nn,
        "total_items": total_items,
        "total_price": total_price,
        "discount": discount_percent,
        "final_amount": int(final_amount),
    }

    return render(request,"cart.html",context)

def add_to_cart(request, item_type, ids):
    user_idx=request.session.get("user_id")
    
    if not user_idx:
         return redirect("/login_user")    

    x = request.session.get("user_email")

    if not x:
        return redirect("/login_user")

    customer = REGISTERX.objects.get(email=x)

    if item_type == "food":
        item = FOODS.objects.get(id=ids)

    elif item_type == "drink":
        item = DRINKS.objects.get(id=ids)

    elif item_type == "sweet":
        item = SWEETS.objects.get(id=ids)

    elif item_type == "home_food":
        item = all_food.objects.get(id=ids)

    else:
        return redirect("/home")

    cart, created = cart_user.objects.get_or_create(userx=customer)

    CART.objects.create(
        x1=cart,
        image=item.image,
        title=item.title,
        price=item.price,
        old_price=item.old_price,
    )

    # SUCCESS MESSAGE
    messages.success(request, f"{item.title} added to cart successfully ✅")

    return redirect("/home")

# def remove_cart(request,count_id):
#     x = CART.objects.get(id=count_id)
#     x.delete()
#     fr = CART.objects.all()
#     nn= request.session["user_name"]
#     print(fr)
#     d={"data":fr,"userx":nn}
#     return render(request,"cart.html",d)

def remove_cart(request,count_id):
    item = CART.objects.get(id=count_id)
    item.delete()
    messages.success(request, f"{item.title} Remove from to cart successfully ✅")
    return redirect("/cart")


def get_cart_count(request):
    total_items = 0

    user_email = request.session.get("user_email")

    if user_email:
        try:
            customer = REGISTERX.objects.get(email=user_email)

            cart_obj, created = cart_user.objects.get_or_create(userx=customer)

            total_items = CART.objects.filter(x1=cart_obj).count()

        except:
            pass

    return total_items



def searchx(request):

    if request.method == "POST":

        allx = request.POST.get("find")

        # agar input empty ho
        if allx == "":
            return redirect("/home")

        # search query
        allx = allx.strip().lower()
        foodx= FOODS.objects.filter(title__icontains=allx)
        sweetx = SWEETS.objects.filter(title__icontains=allx)
        drinkx= DRINKS.objects.filter(title__icontains=allx)

        context = {
            "food": foodx,"sweet":sweetx,"drink":drinkx,"total_items": get_cart_count(request) }

        return render(request, "search.html", context)

    return render(request, "search.html")


        

# email                   password        name



# tarun@gmail.com         tarun123       tarun
# sourabh@gmail.com       sourabh123     sourabh
# sumit@gmail.com         sumit123       sumit
# avika@gmail.com         avika123       avika
# neeshu@gmail.com        nishu123       nishu
# khushi@gmail.com        khushi123      khushi