from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages, auth
from django.contrib.auth.models import User
from django.core.mail import send_mail,EmailMessage
from django.conf import settings

#def home(request):
#     return HttpResponse("Hello, Dhwanit! This is your custom response.")

def demo(request):
     return HttpResponse("This is a demo page.")

def login(request):
     return render(request, 'user/login.html')

def home(request):
     return render(request, 'user/home.html') 

def register(request):
     return render(request, 'user/register.html')

def store(request):
     myfname    = request.POST.get("fname")
     mylname    = request.POST.get("lname")
     myemail    = request.POST.get("email")
     myusername = request.POST.get("username") 
     mypassword = request.POST.get("password")
     myconfirmpassword = request.POST.get("confirm_password")

     # Validate required fields
     if not all([myfname, mylname, myemail, myusername, mypassword, myconfirmpassword]):
          messages.error(request, "All fields are required.")
          return redirect('/user/register')

     if mypassword == myconfirmpassword:
          # Check if username already exists
          if User.objects.filter(username=myusername).exists():
               messages.error(request, "Username already exists. Please choose a different username.")
               return redirect('/user/register')
          User.objects.create_user(first_name=myfname, last_name=mylname, username=myusername, email=myemail, password=mypassword)
          messages.success(request, "Registration Successfull")
          return redirect('/user/login')
     else:
          messages.error(request, "Password and Confirm Password does not match")
          return redirect('/user/register')

def login_check(request):
     myusername = request.POST.get("username")
     mypassword = request.POST.get("password")

     result = auth.authenticate(username=myusername,password=mypassword)

     if result is None:
          messages.error(request, "Invalid Username or Password")
          return redirect('/user/login')
     else:
          auth.login(request, result)
          return redirect('/user/home')

def logout(request):
     auth.logout(request)
     return redirect('/user/login')



from django.shortcuts import render

from django.contrib import messages
from django.shortcuts import redirect

def email_sender(request):
    if request.method == "POST":
        to_email = request.POST.get("to")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        uploaded_file = request.FILES.get("attachment")

        if not to_email or not subject or not message:
            messages.error(request, "Please fill in all required fields.")
            return redirect('home')

        email = EmailMessage(
            subject=subject,
            body=message,
            from_email=settings.EMAIL_HOST_USER,
            to=[to_email]
        )

        if uploaded_file:
            email.attach(uploaded_file.name, uploaded_file.read(), uploaded_file.content_type)

        try:
            sent = email.send()
            if sent:
                if uploaded_file:
                    messages.success(request, "Email With Attachment sent successfully.")
                else:
                    messages.success(request, "Email sent successfully.")
            else:
                messages.error(request, "Failed to send email.")
            return redirect('home')
        except Exception as e:
            messages.error(request, f"Failed to send email: {str(e)}")
            return redirect('home')
    else:
        messages.error(request, "Invalid request method.")
        return redirect('home')
