from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class LoginView(TokenObtainPairView):
   def post(self, request, *args, **kwargs):
      response = super().post(request, *args, **kwargs)
      
      if response.status_code == 200:
         access_token = response.data.get('access')
         refresh_token = response.data.get('refresh')
         
         response.set_cookie(
            key=settings.SIMPLE_JWT['AUTH_COOKIE'],
            value=access_token,
            expires=settings.SIMPLE_JWT['ACCESS_TOKEN_LIFETIME'],
            secure=settings.SIMPLE_JWT['AUTH_COOKIE_SECURE'],
            httponly=settings.SIMPLE_JWT['AUTH_COOKIE_HTTP_ONLY'],
            samesite=settings.SIMPLE_JWT['AUTH_COOKIE_SAMESITE']
         )
         
         response.set_cookie(
            key=settings.SIMPLE_JWT['AUTH_COOKIE_REFRESH'],
            value=refresh_token,
            expires=settings.SIMPLE_JWT['REFRESH_TOKEN_LIFETIME'],
            secure=settings.SIMPLE_JWT['AUTH_COOKIE_SECURE'],
            httponly=settings.SIMPLE_JWT['AUTH_COOKIE_HTTP_ONLY'],
            samesite=settings.SIMPLE_JWT['AUTH_COOKIE_SAMESITE']
         )
         
         del response.data['access']
         del response.data['refresh']

         response.data['message'] = "Login successful"
         
         username = request.data.get('username')
         user = User.objects.get(username=username)
         response.data['role'] = user.role

      return response

class LogoutView(APIView):
   def post(self, request, *args, **kwargs):
      response = Response({"message": "Logout successful"}, status=status.HTTP_200_OK)
      
      response.delete_cookie(settings.SIMPLE_JWT['AUTH_COOKIE'])
      response.delete_cookie(settings.SIMPLE_JWT['AUTH_COOKIE_REFRESH'])
      
      return response