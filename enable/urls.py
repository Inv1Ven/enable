from django.urls import path
from . import views

app_name = 'enable'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('members/', views.MemberListView.as_view(), name='member_list'),
    path('tag/<str:tag_slug>/', views.MemberListView.as_view(), name='member_list_by_tag'),
    path('members/<int:year>/<int:month>/<int:day>/<slug:slug>/', views.member_detail, name='member_detail'),
    path('concerts/', views.ConcertListView.as_view(), name='concert_list'),
    path('<int:pk>/like/', views.like_member, name='like_member'),
]