from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *


class SuvAPIView(APIView):

    def get(self, request):
        suvlar = Suv.objects.all()
        serializer = SuvSerializer(suvlar, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SuvSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

from rest_framework import generics


class BuyurtmaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer


class AdminListAPIView(generics.ListAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer


class AdminRetrieveAPIView(generics.RetrieveAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer


class HaydovchiListAPIView(generics.ListAPIView):
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer


class HaydovchiRetrieveAPIView(generics.RetrieveAPIView):
    queryset = Haydovchi.objects.all()
    serializer_class = HaydovchiSerializer


from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import generics
from .models import Buyurtma
from .serializers import BuyurtmaSerializer


class BuyurtmaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['suv', 'mijoz']
    ordering_fields = ['sana']

from rest_framework.filters import SearchFilter

class MijozListAPIView(generics.ListAPIView):
    queryset = Mijoz.objects.all()
    serializer_class = MijozSerializer

    filter_backends = [SearchFilter]
    search_fields = ['ism', 'tel']


