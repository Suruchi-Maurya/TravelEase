from django.shortcuts import render, HttpResponse

from myapp.models import Contact, Signup, Package


# Create your views here.
def index(request):
    data = Package.objects.all()
    return render(request,'index.html', {"data":data})
def book(request):
    return render(request,'book.html')
def contact(request):
    return render(request,'contact.html')
def gallery(request):
    return render(request,'gallery.html')
def package(request):
    return render(request,'package.html')
def services(request):
    return render(request,'services.html')
def about(request):
    return render(request,'about.html')

def contactcode(request):
    a=request.POST.get('name')
    b=request.POST.get('email')
    c=request.POST.get('mobile')
    d=request.POST.get('message')
    Contact.objects.create(name=a,email=b,mobile=c,message=d)
    return HttpResponse("<script>alert('Data Have been sent ! have a good day !'); window.location.href='../contact'</script>")

def signup(request):
    return render(request, 'signup.html')

def signupcode(request):
    a=request.POST.get('name')
    b=request.POST.get('email')
    c=request.POST.get('mobile')
    d=request.POST.get('password')
    Signup.objects.create(name=a,email=b,mobile=c,password=d)
    return HttpResponse("<script>alert('Sign Up successfull !'); window.location.href='../loginn'</script>")

def loginn(request):
    return render(request, 'login.html')

def logincode(request):
    a=request.POST.get('email')
    b=request.POST.get('password')
    data = Signup.objects.filter(email=a).first()
    if not data:
        return HttpResponse("<script>alert('Email is wrong  !'); window.location.href='../loginn'</script>")
    if data.password != b:
        return HttpResponse("<script>alert('Password is wrong !'); window.location.href='../loginn'</script>")
    else:
        request.session['email'] = data.email
        return HttpResponse("<script>alert('Login Successfull !'); window.location.href='../dashboard'</script>")

def dashboard(request):
    sesid=request.session.get('email')
    if not sesid:
        return HttpResponse("<script>alert('Login First then open Dashboard !'); window.location.href='../loginn'</script>")
    data = Contact.objects.all()
    data1 = Signup.objects.all()
    return render(request, 'dashboard.html', {'data':data, 'data1':data1})

def addpackage(request):
    img=request.FILES.get('img')
    name=request.POST.get('name')
    description=request.POST.get('desc')
    price=request.POST.get('price')
    Package.objects.create(image=img,name=name,details=description,price=price)
    return HttpResponse("<script>alert('Package add successfully !'); window.location.href='../dashboard'</script>")







