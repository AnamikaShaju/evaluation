from django.shortcuts import redirect, render

from student_app.form import studentform
from student_app.models import student_manage


# Create your views here.
def student_add(request):
    form = studentform()
    if request.method == 'POST':
        form_data =studentform(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect("stdview")
    return render(request,'student_add.html',{'form':form})



def student_view(request):
    data  = student_manage.objects.all()

    return render(request,'student_view.html',{'data':data})


def student_delete(request,id):
    obj= student_manage.objects.get(id=id)
    obj.delete()
    return redirect("stdview")


def student_update(request,id):
    obj= student_manage.objects.get(id=id)
    form = studentform(instance=obj)
    if request.method == 'POST':
        form_data= studentform(request.POST,request.FILES,instance=obj)
        if form_data.is_valid():
            form_data.save()
            return redirect("stdview")
    return render(request,'student_update.html',{'form':form})
