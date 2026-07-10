from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Post, User
from .serializers import PostSerializer, UserSerializer, CommentSerializer

class PostCreateView(generics.CreateAPIView):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class FeedView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        limit = min(int(request.GET.get('limit', 20)), 50)
        cursor = request.GET.get('cursor')
        following_ids = request.user.following.values_list('followed_id', flat=True)
        qs = Post.objects.filter(author__in=following_ids)
        if cursor:
            qs = qs.filter(created_at__lt=cursor)
        results = qs.order_by('-created_at')[:limit]
        serializer = PostSerializer(results, many=True)
        next_cursor = results.last().created_at.isoformat() if results else None
        return Response({'results': serializer.data, 'next_cursor': next_cursor})

class UserProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    lookup_field = 'username'
