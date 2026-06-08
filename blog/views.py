from django.shortcuts import render, get_object_or_404 
from django.http import HttpResponse
from datetime import datetime 
from . import models


def fighters_list_view(request):
    if request.method == 'GET':
        fighter = models.Fighter.objects.all().order_by('-id')
        facts = models.FactsMk.objects.all().order_by('-id')
        context = {
            'fighters':  fighter,
            'facts': facts
                }
    return render(request, template_name='fighters/fighters_list.html', context=context)


def fighter_detail_view(request, id):
    if request.method == 'GET':
        fighter_id = get_object_or_404(models.Fighter, id=id)
        context = {
            'fgt_id': fighter_id
        }
    return render(request, template_name='fighters/fighter_detail.html', context=context)


def home_view(request):
    if request.method == 'GET':
        return HttpResponse('Hello World')
    
def persons_mk_view(requsest):
    if requsest.method == 'GET':
        context = {
            'title': 'Scorpion',
            'name': 'Hanzo Hasashi',
            'time': datetime.now(),
            'capabilities':[
                'kunai',
                'katana',
                'fire',
                'fatality fire',
            ] 
        }
    return render(requsest, 'persons_mk.html', context)