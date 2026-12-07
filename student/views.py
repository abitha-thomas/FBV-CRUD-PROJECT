from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer

#multiple student
@api_view(['GET'])
def get_students(request):
    stu = Student.objects.all()
    serializer = StudentSerializer(stu , many = True)
    return Response(serializer.data,status=status.HTTP_200_OK)


#specific student
@api_view(['GET'])
def get_student(request , pk):
    try:
        stu = Student.objects.get(id = pk)
    except Student.DoesNotExist :  
        return Response({"error" : "student not found"},status=status.HTTP_404_NOT_FOUND) 
    serializer = StudentSerializer(stu)
    return Response(serializer.data , status=status.HTTP_200_OK)

@api_view(["POST"])
def create_student(request):
    if request.method == "POST":
        serializer = StudentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : "student created"} , status=status.HTTP_201_CREATED)
        return Response({'message' : 'invalid data'})
    return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_student(request,pk):
    stu = Student.objects.get(id = pk)
    stu.delete()
    return Response({"message" : 'student deleted successfully!'},status=status.HTTP_200_OK)


@api_view(['PUT'])
def update_student(request,pk):
    # stu = get_object_or_404(Student , id = pk)
    try:
     stu = Student.objects.get(id = pk)
    except Student.DoesNotExist:
        return Response({"message" :'Student not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = StudentSerializer(stu, data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message" : "student data updated"}, status=status.HTTP_200_OK)
    return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

