from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from  rest_framework.response import Response

from configapp.models import Movie, Actor
from configapp.serializers import MovieSerializer, ActorSerializer


# Create your views here.



@api_view(['GET','POST'])
def get_post(request):
    if request.method == 'GET':
        data = { "salom":"dunyo"}
        return Response (data=data)
    elif request.method == 'POST':
        print(request.data)
        return Response (data={ "salom":"qabul qilindi"})


@api_view(['GET','POST'])
def movie_api(request):
    if request.method == 'GET':
        movie = Movie.objects.all()
        serializer = MovieSerializer(movie, many=True)
        return Response (data=serializer.data, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response (data=serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=serializer.data, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST'])
def actor_api(request):
    if request.method == 'GET':
        movie = Actor.objects.all()
        serializer = ActorSerializer(data=movie, many=True)
        return Response (data=serializer.data, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = ActorSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response (data=serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=serializer.data, status=status.HTTP_400_BAD_REQUEST)