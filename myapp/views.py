from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Person
from .serializers import PersonSerializer
from .utils import apiresponse
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser

class PersonListAPIView(APIView):
    def get(self, request,format=True):
        persons = Person.objects.all()
        serializer = PersonSerializer(persons, many=True)
        return apiresponse(
            data=serializer.data, 
            message="Person List retrieved.", 
            statuscode=status.HTTP_200_OK
        )

    def post(self, request,format=True):
        serializer = PersonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return apiresponse(
                data=serializer.data, 
                message="Person created successfully.", 
                statuscode=status.HTTP_201_CREATED
            )
        return apiresponse(
            data=None, 
            message="Validation error.", 
            statuscode=status.HTTP_400_BAD_REQUEST, 
            errors=serializer.errors
        )

class PersonDetailAPIView(APIView):
    parser_classes = [JSONParser, FormParser, MultiPartParser]

    def get(self, request, pk,format=True):
        person = get_object_or_404(Person, pk=pk)
    
        serializer = PersonSerializer(person)
        return apiresponse(
            data=serializer.data, 
            message=f"Person with ID {pk} retrieved successfully.", 
            statuscode=status.HTTP_200_OK
        )

    def put(self, request, pk,format=True):
        person = get_object_or_404(Person, pk=pk)
        serializer = PersonSerializer(person, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return apiresponse(
                data=serializer.data, 
                message=f"Person with ID {pk} updated successfully.", 
                statuscode=status.HTTP_200_OK
            )
        return apiresponse(
            data=None, 
            message="Validation error.", 
            statuscode=status.HTTP_400_BAD_REQUEST, 
            errors=serializer.errors
        )

    def patch(self, request, pk,format=True):
        person = get_object_or_404(Person, pk=pk)
        serializer = PersonSerializer(person, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return apiresponse(
                data=serializer.data, 
                message=f"Person with ID {pk} partially updated.", 
                statuscode=status.HTTP_200_OK 
            )
        return apiresponse(
            data=None, 
            message="Validation error.", 
            statuscode=status.HTTP_400_BAD_REQUEST, 
            errors=serializer.errors
        )

    def delete(self, request, pk,format=True):
        person = get_object_or_404(Person, pk=pk)
        person.delete()
        return apiresponse(
            data=None, 
            message=f"Person with ID {pk} deleted.", 
            statuscode=status.HTTP_200_OK 
        )