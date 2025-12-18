from django.http import HttpResponse
from django.shortcuts import render
from contactservice.models import contactservice
from django.contrib import messages
from django.shortcuts import redirect
from django.core.mail import EmailMessage
from django.conf import settings
from signupbutton.models import signupbutton
from django.template.loader import render_to_string
from django.utils import timezone
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from roadmap.models import RoadmapItem
import requests
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from BlogPost.models import BlogPost
from aboutus.models import TeamMember
from services.models import Service

def HomePage(request):  
    return render(request, "index.html")
def about(request):
    team_members = TeamMember.objects.filter(is_active=True)
    return render(request, "about.html", {
        "team": team_members
    })


def contact(request):
    if request.method == "POST":
        yourname = request.POST.get("yourname")
        youremail = request.POST.get("youremail")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        alldata = contactservice(
            yourname=yourname,
            youremail=youremail,
            subject=subject,
            message=message
        )
        

        try:
            validate_email(youremail)
        except ValidationError:
            messages.error(request, "❌🫤 Please enter a valid email address.",extra_tags="contact_msg")
            return redirect("contact")
        alldata.save()
        
        html_message = render_to_string('contacttem.html', {
            'name':yourname,
            'email': youremail,
            'subject':subject,
            'message':message,
            'now': timezone.now(),
        })
        user_email = EmailMessage(
            subject="🎉👻 Thanks for connecting us 🫰!",
            body=html_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[youremail],
        )
        user_email.content_subtype = "html"
        user_email.send(fail_silently=True)  # avoid crash if email fails

        # ✅ Step 5: Notify admin
        admin_email = EmailMessage(
            subject="🙋🤝New contact",
            body=f"New contact\n Email: {youremail}"
                 f"Name: {yourname}\n"
                 f"Subject: {subject}\n"
                 f"Message:\n{message}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=['youremail'],
        )
        admin_email.send(fail_silently=True)
        list(messages.get_messages(request))
        # ✅ Step 6: Show success message
        messages.success(request, " ✨Thank you for contacting us!",extra_tags="contact_msg")
    # Always return a response, even for GET
    return render(request, "contact.html")

def error(request):
  return render(request, "404.html")
def faq(request):
  return render(request, "faq.html")
def feature(request):
  return render(request, "feature.html")
def roadmap(request):
  roadmap_items=RoadmapItem.objects.all()
  return render(request, "roadmap.html",{'roadmap_items':roadmap_items})
def HomePage(request):
    roadmap_items = RoadmapItem.objects.all()
    team_members = TeamMember.objects.filter(is_active=True)
    services = Service.objects.filter(is_active=True)

    return render(request, 'index.html', {
        'roadmap_items': roadmap_items,
        'team': team_members,
        'services': services,
    })


def service(request):
    services = Service.objects.filter(is_active=True)
    return render(request, "service.html", {'services': services})

def token(request):
  return render(request, "token.html")
def signupbutton_v(request):
    if request.method == 'POST':
        email = request.POST.get('youremail')

        # ✅ Step 1: Validate email format
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "❌🫤 Please enter a valid email address.",extra_tags="signup_msg")
            return redirect(request.META.get('HTTP_REFERER', '/'))
        
        # ✅ Step 2: Check for duplicates
        if signupbutton.objects.filter(youremail=email).exists():
            messages.info(request, "ℹ️ 😶‍🌫️You’re already subscribed!",extra_tags="signup_msg")
            return redirect(request.META.get('HTTP_REFERER', '/'))

        # ✅ Step 3: Save new subscriber
        new_data = signupbutton(youremail=email)
        new_data.save()

        # ✅ Step 4: Send confirmation email to user
        html_message = render_to_string('templates/signupbutton.html', {
            'email': email,
            'now': timezone.now(),
        })
        user_email = EmailMessage(
            subject="🎉 Thanks for Subscribing!",
            body=html_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[email],
        )
        user_email.content_subtype = "html"
        user_email.send(fail_silently=True)  # avoid crash if email fails

        # ✅ Step 5: Notify admin
        admin_email = EmailMessage(
            subject="New Newsletter Signup",
            body=f"New subscriber: {email}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=['youremail'],
        )
        admin_email.send(fail_silently=True)
        list(messages.get_messages(request))
        # ✅ Step 6: Show success message
        messages.success(request, " ✨Thank you for signing up!",extra_tags="signup_msg")

    return redirect(request.META.get('HTTP_REFERER', '/'))










def crypto_data(request):
    url = "https://api.coinpaprika.com/v1/tickers"
    response = requests.get(url)
    coins = response.json()[:10] if response.status_code == 200 else []

    data = []
    for coin in coins:
        logo_url = f"https://coinpaprika.com/images/coins/{coin['id'].split('-')[0]}/logo.png"

        data.append({
            "name": coin["name"],
            "symbol": coin["symbol"],
            "price": round(coin["quotes"]["USD"]["price"], 2),
            "percent_change_24h": round(coin["quotes"]["USD"]["percent_change_24h"], 2),
            "logo": logo_url
        })

    print(data)   # <--- CHECK HERE
    return JsonResponse({"coins": data})







from django.contrib.auth.decorators import login_required
@login_required

def dashboard(request):
    print(request.user.username)  # prints logged-in user's username
    return render(request, "dashboard.html", {"user": request.user})



from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "signup2.html", {"form": form})



def blog(request):
    # Fetch all blog posts, newest first
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'blog.html', {'posts': posts})

def blog_detail(request, pk):
    # Fetch a single post by ID (pk)
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blog_detail.html', {'post': post})