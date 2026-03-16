from django.urls import path
from .views import (
    register_user, logout_user, google_login, 
    hello_world, admin_dashboard_data, customer_profile_data
)

urlpatterns = [
    path('register/', register_user, name='register'),
    path('logout/', logout_user, name='logout'),
    path('google-login/', google_login, name='google_login'),
    path('test-auth/', hello_world, name='test_auth'),
    path('admin-data/', admin_dashboard_data, name='admin_data'),
    path('customer-data/', customer_profile_data, name='customer_data'),
]