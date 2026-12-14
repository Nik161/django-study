from api.models import CourseResourse, CategoryResourse
from tastypie.api import Api
from django.urls import path, include

api = Api(api_name="v1")
api.register(CourseResourse())
api.register(CategoryResourse())


# api/v1/courses/  GET, POST
# api/v1/courses/1/ GET, DELETE
# api/v1/categories/  GET
# api/v1/categories/1/ GET

# For POST, DELETE add header
# Key: Authorization
# Value: ApiKey nikolai:.......

urlpatterns = [
    path("", include(api.urls), name="index")
]
