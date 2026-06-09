from django.urls import path
from .import views

urlpatterns = [
    path('note/', views.create, name='create_note'),
    path('view/<int:id>/', views.single_view, name='view_page'),
    path('update/', views.update_view, name='update_page'),
    path('delete/<int:id>/', views.delete_view, name='delete_page'),
    
]