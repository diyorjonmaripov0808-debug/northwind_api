from  rest_framework import serializers

from configapp.models import Movie, Actor


class MovieSerializer(serializers.ModelSerializer):

    class Meta:
        meta = Movie
        fields = ['name','year','genre','actor']

class ActorSerializer(serializers.ModelSerializer):

    class Meta:
        meta = Actor
        fields = ['name','birthdate']
