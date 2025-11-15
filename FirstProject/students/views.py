from django.shortcuts import render,redirect
from .models import Student

# Create your views here.

def student_home(request):
    # Get all student records
    s = Student.objects.all().values()

    # Apply filter if 'search' query is present
    if request.GET.get('search'):
        s = Student.objects.filter(name__icontains=request.GET.get('search')).values()

    # Pass student data to template
    context = {
        'students': s
    }
    return render(request, 'stud/home.html', context)



def student_add(request):
    if request.method=='POST':
        sname=request.POST.get('studentname')
        age=request.POST.get('studentage')
        email=request.POST.get('studentemail')
        address=request.POST.get('studentaddress')
        image=request.FILES.get('studentimage')
        Student.objects.create(name=sname,age=age,email=email,address=address,image=image)
        return redirect('/students/home/')
    return render(request,'stud/add_student.html')

def student_delete(request,id):
    s=Student.objects.get(id=id)
    s.delete()
    return redirect('/students/home/')

def student_update(request,id):
    s=Student.objects.get(id=id)

    if request.method=="POST":
        sname=request.POST.get("studentname")
        age=request.POST.get("studentage")
        address=request.POST.get("studentaddress")
        email=request.POST.get("studentemail")
        image=request.FILES.get("studentimage")

        ##changes of any above field back to database(object)
        s.name=sname
        s.age=age
        s.address=address
        s.email=email
        if image:
            s.image=image
        s.save()
        return redirect('/students/home')
    return render(request,'stud/update_student.html',{'student':s})


       