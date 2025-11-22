from django.shortcuts import render,redirect
from mainapp.models import 	*

# Create your views here.




def index(request):
	Profile_image =Profile.objects.last()
	return render(request,'mainapp/index.html',{'profile_image':Profile_image})
def projects(request):
	pro =project.objects.all()
	return render(request,"mainapp/projects.html", {'pro':pro})

from mainapp.form import ContactMessageForm

def contact(request):
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')  
    else:
        form = ContactMessageForm()

    return render(request, "mainapp/contact.html", {'form': form})



def resume(request):
	return render(request,"mainapp/resume.html")
