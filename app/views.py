from django.shortcuts import render

# Create your views here.
from app.models import*
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.http import HttpResponse
from django.urls import reverse_lazy
class SchoolList(ListView):
    model=School
    #queryset=School.objects.filter(scname='Pyspiders')
    #template_name=
    ordering=['scname']
    context_object_name='schools'
    

def pkbyurl(request,pk):
    return HttpResponse(f"<h1> How are you {pk}</h1>")

class SchoolDetail(DetailView):
    model=School
    #queryset=School.objects.get(pk=1)--->in-built in DetailView class
    context_object_name='scobject'
    


class SchoolCreate(CreateView):
    model=School
    fields='__all__'
    success_url = reverse_lazy('SchoolList') #only for this CreateView will support success_url not for author view

class SchoolUpdate(UpdateView):
    model=School
    fields='__all__'    
    success_url = reverse_lazy('SchoolList') #only for this UpdateView will support success_url not for author view

class SchoolDelete(DeleteView):
    model=School
    context_object_name='schoolobject' 
    success_url = reverse_lazy('SchoolList') #only for this DeleteView will support success_url not for author view


