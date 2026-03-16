from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from .permissions import IsAdminRole, IsCustomerRole

from google.oauth2 import id_token
from google.auth.transport import requests as google_requests

from .serializers import UserRegistrationSerializer

User = get_user_model()



@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    
    try:
        refresh_token = request.data["refresh"]
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({"message": "Successfully logged out."}, status=status.HTTP_205_RESET_CONTENT)
    except Exception as e:
        return Response({"error": "Invalid token or bad request"}, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
@permission_classes([AllowAny])
def google_login(request):
   
    token = request.data.get('token') # ID token sent from Frontend
    google_client_id = "701428783937-0nk953k97jbvg4rr9e5fesojqojoqphe.apps.googleusercontent.com" # Replace with your actual Client ID

    try:
        
        idinfo = id_token.verify_oauth2_token(token, google_requests.Request(), google_client_id)
        email = idinfo['email']
        first_name = idinfo.get('given_name', '')
        last_name = idinfo.get('family_name', '')

       
        user, created = User.objects.get_or_create(email=email, defaults={
            'username': email.split('@')[0],
            'first_name': first_name,
            'last_name': last_name,
            'role': 'CUSTOMER'
        })

        
        refresh = RefreshToken.for_user(user)

        access_token = refresh.access_token
        access_token['role'] = user.role
        access_token['username'] = user.username
        
       
        return Response({
            'refresh': str(refresh),
            'access': str(access_token),
            'role': user.role,
            'is_new_user': created
        })

    except ValueError:
        return Response({'error': 'Invalid Google token'}, status=status.HTTP_400_BAD_REQUEST)


# 4. Your existing test endpoint (Protected Route)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def hello_world(request):
    
    
    return Response({
        "message": f"Hello {request.user.username}! You are logged in as a {request.user.role}."
    })

@api_view(['GET'])
@permission_classes([IsAdminRole]) # <--- Only Admins allowed!
def admin_dashboard_data(request):
   
    return Response({
        "admin_data": "Here is the total revenue and platform statistics.",
        "user": request.user.username
    })


@api_view(['GET'])
@permission_classes([IsCustomerRole]) 
def customer_profile_data(request):
    
    return Response({
        "customer_data": "Here are your personal past agricultural orders.",
        "user": request.user.username
    })