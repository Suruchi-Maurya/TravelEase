from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth.hashers import make_password, check_password

from myapp.models import Contact, Signup, Package, Booking


# ─────────────────────────────────────────
# Page views
# ─────────────────────────────────────────

def index(request):
    data = Package.objects.all()
    return render(request, 'index.html', {"data": data})


def book(request):
    return render(request, 'book.html')


def contact(request):
    return render(request, 'contact.html')


def gallery(request):
    return render(request, 'gallery.html')


def package(request):
    return render(request, 'package.html')


def services(request):
    return render(request, 'services.html')


def about(request):
    return render(request, 'about.html')


# ─────────────────────────────────────────
# Contact form handler
# ─────────────────────────────────────────

def contactcode(request):
    if request.method != 'POST':
        return redirect('contact/')

    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    mobile = request.POST.get('mobile', '').strip()
    message = request.POST.get('message', '').strip()

    # Server-side validation
    if not name or not email or not message:
        return HttpResponse(
            "<script>alert('Please fill in all required fields.'); window.location.href='../contact'</script>"
        )

    Contact.objects.create(name=name, email=email, mobile=mobile, message=message)
    return HttpResponse(
        "<script>alert('Message sent! We will get back to you soon.'); window.location.href='../contact'</script>"
    )


# ─────────────────────────────────────────
# Booking form handler
# ─────────────────────────────────────────

def bookingcode(request):
    if request.method != 'POST':
        return redirect('/book/')

    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    destination = request.POST.get('destination', '').strip()
    people = request.POST.get('people', '').strip()
    arrival = request.POST.get('arrival', '').strip()
    leaving = request.POST.get('leaving', '').strip()
    notes = request.POST.get('notes', '').strip()

    # Server-side validation
    if not name or not email or not destination or not arrival or not leaving:
        return HttpResponse(
            "<script>alert('Please fill in all required fields.'); window.location.href='../book/'</script>"
        )

    Booking.objects.create(
        name=name,
        email=email,
        destination=destination,
        people=people,
        arrival=arrival,
        leaving=leaving,
        notes=notes,
    )
    return HttpResponse(
        f"<script>alert('Thank you {name}! Your trip to {destination} has been booked successfully!'); window.location.href='../'</script>"
    )


# ─────────────────────────────────────────
# Auth — Sign Up
# ─────────────────────────────────────────

def signup(request):
    return render(request, 'signup.html')


def signupcode(request):
    if request.method != 'POST':
        return redirect('/signup/')

    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    mobile = request.POST.get('mobile', '').strip()
    password = request.POST.get('password', '').strip()

    # Server-side validation
    if not name or not email or not password:
        return HttpResponse(
            "<script>alert('Please fill in all required fields.'); window.location.href='../signup'</script>"
        )

    # Prevent duplicate registrations
    if Signup.objects.filter(email=email).exists():
        return HttpResponse(
            "<script>alert('An account with this email already exists. Please login.'); window.location.href='../loginn'</script>"
        )

    # Hash password before saving — never store plain text
    hashed_password = make_password(password)
    Signup.objects.create(name=name, email=email, mobile=mobile, password=hashed_password)
    return HttpResponse(
        "<script>alert('Sign Up successful! Please login.'); window.location.href='../loginn'</script>"
    )


# ─────────────────────────────────────────
# Auth — Login
# ─────────────────────────────────────────

def loginn(request):
    return render(request, 'login.html')


def logincode(request):
    if request.method != 'POST':
        return redirect('/loginn/')

    email = request.POST.get('email', '').strip()
    password = request.POST.get('password', '').strip()

    # Server-side validation
    if not email or not password:
        return HttpResponse(
            "<script>alert('Please enter your email and password.'); window.location.href='../loginn'</script>"
        )

    user = Signup.objects.filter(email=email).first()

    if not user:
        return HttpResponse(
            "<script>alert('No account found with this email.'); window.location.href='../loginn'</script>"
        )

    # Verify hashed password using Django's check_password()
    if not check_password(password, user.password):
        return HttpResponse(
            "<script>alert('Incorrect password. Please try again.'); window.location.href='../loginn'</script>"
        )

    # Store session
    request.session['email'] = user.email
    request.session['user_name'] = user.name
    return HttpResponse(
        "<script>alert('Login successful! Welcome back.'); window.location.href='../dashboard'</script>"
    )


# ─────────────────────────────────────────
# Auth — Logout
# ─────────────────────────────────────────

def logout(request):
    """Clear the session and redirect to the login page."""
    request.session.flush()
    return HttpResponse(
        "<script>alert('You have been logged out successfully.'); window.location.href='../loginn'</script>"
    )


# ─────────────────────────────────────────
# Dashboard (session-protected)
# ─────────────────────────────────────────

def dashboard(request):
    if not request.session.get('email'):
        return HttpResponse(
            "<script>alert('Please login first to access the Dashboard.'); window.location.href='../loginn'</script>"
        )

    contacts = Contact.objects.all()
    users = Signup.objects.all()
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'dashboard.html', {
        'data': contacts,
        'data1': users,
        'bookings': bookings,
        'user_name': request.session.get('user_name', 'Admin'),
    })


# ─────────────────────────────────────────
# Add package (dashboard action)
# ─────────────────────────────────────────

def addpackage(request):
    if not request.session.get('email'):
        return HttpResponse(
            "<script>alert('Please login first.'); window.location.href='../loginn'</script>"
        )

    if request.method != 'POST':
        return redirect('/dashboard/')

    img = request.FILES.get('img')
    name = request.POST.get('name', '').strip()
    description = request.POST.get('desc', '').strip()
    price = request.POST.get('price', '').strip()

    if not img or not name or not description or not price:
        return HttpResponse(
            "<script>alert('Please fill in all package fields.'); window.location.href='../dashboard'</script>"
        )

    Package.objects.create(image=img, name=name, details=description, price=price)
    return HttpResponse(
        "<script>alert('Package added successfully!'); window.location.href='../dashboard'</script>"
    )
