from django.urls import path 
from . import views 

urlpatterns = [
    path('home/', views.home_view, name='home'),
    path('persons_mk/', views.persons_mk_view, name='persons_mk'),
    path('fighters_list/', views.fighters_list_view, name='fighters_list'),
    path('fighter_detail/<int:id>/', views.fighter_detail_view, name='fgt_id'),
]
