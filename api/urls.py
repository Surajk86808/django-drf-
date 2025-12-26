from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

routers = DefaultRouter()
routers.register('employees',views.EmployeeViewSet,basename='employees')


urlpatterns = [
    # Define your API endpoints here
    #student endpoints
    path('students/',views.studentView),
    path('students/<int:id>/',views.studentDetailView),
    
    # prediction endpoints
    path('predictions/',views.predictionView),
    path('predictions/<int:id>/',views.predictionDetailView),
    
    # employee endpoints
    # path('employees/',views.Employees.as_view()),
    # path('employees/<int:pk>/',views.EmployeeDetail.as_view()),
    path('', include(routers.urls)),
    
    path('blogs/', views.BlogsViewSet.as_view()),
    
    path('blogs/<int:pk>/', views.BlogDetailViewSet.as_view()),

    path('blogs/<int:blog_id>/comments/', views.CommentsViewSet.as_view()),
    
    path('blogs/<int:pk>/comments/<int:comment_id>/', views.CommentDetailViewSet.as_view()),

    path('blogs/<int:blog_id>/comments/<int:comment_id>/replies/',views.CommentReplyViewSet.as_view()),
    
]
