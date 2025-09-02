from django.shortcuts import render,HttpResponse
from .forms import RegForm
# Create your views here.
def reg(request):
    form=RegForm()
    if request.method == 'POST':
        form=RegForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            # form=RegForm()
            return HttpResponse("<h1>registration Successful!..")
        else:
            # form=RegForm
            return render(request,'reg.html',{'form':form,})
    return render(request,'reg.html',{'form':form,})
   
    
