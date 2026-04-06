from rest_framework import generics

from .models import Product
from .serializers import ProductSerializer


class ProductListCreateAPIView(generics.ListCreateAPIView):
	queryset = Product.objects.all().order_by('-created_at')
	serializer_class = ProductSerializer


class ProductDetailAPIView(generics.RetrieveUpdateAPIView):
	queryset = Product.objects.all()
	serializer_class = ProductSerializer
