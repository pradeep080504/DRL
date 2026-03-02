# from django.urls import path, include
# from .views import employees, employee_details
# from .views import EmployeesView, EmployeesDetailsView

# from rest_framework.routers import DefaultRouter
# from .views import EmmployeeViewSet

# router = DefaultRouter()
# router.register('employees', EmmployeeViewSet, 
#                 basename="employee")

# urlpatterns = [
    # path('employees/', employees),
    # path('employee/<int:pk>', employee_details)

#     path('employees/', 
#          EmployeesView.as_view()),
    
#     path('employee/<int:pk>', 
#          EmployeesDetailsView.as_view())

#      path("", include(router.urls))
# ]


from django.urls import path, include
from .views import PostsView, CommentsView,PostDetailsView, CommentsDetailsView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("posts/", PostsView.as_view()),
    path("comments/", CommentsView.as_view()),
    path("post/<int:pk>", PostDetailsView.as_view()),
    path("comment/<int:pk>", CommentsDetailsView.as_view())
]
