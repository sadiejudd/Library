from django.urls import path, include
from libraryapp.api.views import BookListApi, BookDetailApi, LoanApi
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'loans', LoanApi)

urlpatterns = [
    path("book/", BookListApi.as_view()),
    path("book/<int:pk>/", BookDetailApi.as_view()),
    path('', include(router.urls))


]