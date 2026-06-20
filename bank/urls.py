from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('donors/', views.donor_list, name='donor_list'),
    path('donors/add/', views.add_donor, name='add_donor'),
    path('donors/delete/<int:pk>/', views.delete_donor, name='delete_donor'),
    path('requests/', views.request_list, name='request_list'),
    path('requests/add/', views.add_request, name='add_request'),
    path('requests/<int:pk>/<str:action>/', views.update_request_status, name='update_request_status'),
    path('stock/', views.stock_list, name='stock_list'),
]
