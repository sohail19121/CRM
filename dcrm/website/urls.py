from django.urls import path #type: ignore
from . import views #type: ignore

urlpatterns = [
  path('',views.home, name='home'),  # Home page
  #path('login/',views.login_user, name='login'),  
  path('logout/',views.logout_user, name='logout'),  # Logout page
  path('register/',views.register_user, name='register'),  # Register page
  path('record/<int:pk>',views.customer_record, name='record'),  # Register page
  path('delete_record/<int:pk>',views.delete_record, name='delete_record'),  # Register page
  path('add_record/',views.add_record, name='add_record'), # Add page
  path('update_record/<int:pk>/', views.update_record, name='update_record')


]
