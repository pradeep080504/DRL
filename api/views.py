# from .models import Employee
# from .serializer import EmployeeSerializer
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework.decorators import api_view
# from rest_framework.views import APIView
# from rest_framework import mixins, generics, viewsets

# @api_view(["GET", "POST"])
# def employees(request):
#     if request.method == "GET":
#         emp_list = Employee.objects.all()
#         serialize = EmployeeSerializer(emp_list, many=True)
#         return Response(serialize.data, status=status.HTTP_200_OK)
#     elif request.method == "POST":
#         serialize = EmployeeSerializer(data=request.data)
#         if serialize.is_valid():
#             serialize.save()
#             return Response(status=status.HTTP_201_CREATED)
#         return Response(serialize.errors, status=status.HTTP_400_BAD_REQUEST)
    
# @api_view(["GET", "PUT", "DELETE"])
# def employee_details(request, pk):
#     try:
#         emp = Employee.objects.get(emp_id=pk)
#     except Employee.DoesNotExist:
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     if request.method == "GET":
#         serial = EmployeeSerializer(emp)
#         return Response(serial.data, status=status.HTTP_200_OK)
    
#     elif request.method == "PUT":
#         serial = EmployeeSerializer(emp, data=request.data)
#         if serial.is_valid():
#             serial.save()
#             return Response(serial.data, status=status.HTTP_201_CREATED)
        
#     elif request.method == "DELETE":
#         emp.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# class EmployeesView(APIView):
#     def get(self, request):
#         emp_list = Employee.objects.all()
#         serialize = EmployeeSerializer(emp_list, many=True)
#         return Response(serialize.data, status=status.HTTP_200_OK)

#     def post(self, request):
#         serialize = EmployeeSerializer(data=request.data)
#         if serialize.is_valid():
#             serialize.save()
#             return Response(status=status.HTTP_201_CREATED)
#         return Response(serialize.errors, status=status.HTTP_400_BAD_REQUEST)
    
# class EmployeesDetailsView(APIView):
#     def getEmployee(self, pk):
#         try:
#             emp = Employee.objects.get(emp_id=pk)
#             return emp
#         except Employee.DoesNotExist:
#             return Response(status=status.HTTP_404_NOT_FOUND)

#     def get(self, request, pk):
#         emp = self.getEmployee(pk)
#         serial = EmployeeSerializer(emp)
#         return Response(serial.data, status=status.HTTP_200_OK)
        
#     def put(self, request, pk):
#         emp = self.getEmployee(pk)
#         serial = EmployeeSerializer(emp, data=request.data)
#         if serial.is_valid():
#             serial.save()
#             return Response(serial.data, status=status.HTTP_201_CREATED)

#     def delete(self, request, pk):
#         emp = self.getEmployee(pk)
#         emp.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# class EmployeesView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer

#     def get(self, request):
#         return self.list(request)
    
#     def post(self, request):
#         return self.create(request)
    
# class EmployeesDetailsView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer

#     def get(self, request, pk):
#         return self.retrieve(request, pk)
    
#     def put(self, request, pk):
#         return self.update(request, pk)
    
#     def delete(self, request, pk):
#         return self.destroy(request, pk)
 


# class EmployeesView(generics.ListAPIView, generics.CreateAPIView, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer


# class EmployeesView(generics.ListCreateAPIView, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer

# class EmployeesDetailsView(generics.RetrieveAPIView, generics.UpdateAPIView, generics.DestroyAPIView, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
#     lookup_field = 'pk'

# class EmployeesDetailsView(generics.RetrieveUpdateDestroyAPIView, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
#     lookup_field = 'pk'

# class EmmployeeViewSet(viewsets.ModelViewSet):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer

from rest_framework import generics
from .models import Post, Comments
from .serializer import PostSerializer, CommentsSerializer
from .filters import PostFilters
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated

class PostsView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    # filterset_fields = ['title', 'desc']
    # filterset_class = PostFilters
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['desc']
    ordering_fields = ['post_id', 'title']

class CommentsView(generics.ListCreateAPIView):
    queryset = Comments.objects.all()
    serializer_class = CommentsSerializer

class PostDetailsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    lookup_field = 'pk'

class CommentsDetailsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    lookup_field = 'pk'