from django.urls import path
from .views import PostCreateView, FeedView, UserProfileView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('posts/', PostCreateView.as_view(), name='post_create'),
    path('feed/', FeedView.as_view(), name='feed'),
    path('users/<str:username>/', UserProfileView.as_view(), name='user_profile'),
]
