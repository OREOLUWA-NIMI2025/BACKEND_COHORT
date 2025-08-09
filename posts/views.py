from .serializers import PostSerializer
from rest_framework.generics import ListAPIView
from .models import Post




class ListAllPostView(ListAPIView):
    queryset = Post.objects.all()
    serializer_class=PostSerializer






















