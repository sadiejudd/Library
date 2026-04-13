from rest_framework import generics, mixins, viewsets
from libraryapp.models import Book, Author, Loan
from .serilalizers import BookSerializer, AuthorSerializer, LoanSerializer

class BookListApi(
    generics.GenericAPIView,
    mixins.CreateModelMixin, 
    mixins.ListModelMixin
):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def post(self, request):
        return self.create(request)
    
    def get(self, request):
        return self.list(request)
    
    

class BookDetailApi(
    generics.GenericAPIView,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


    
    def get(self, request, pk):
        return self.retrieve(request, pk=pk)

    def put(self, request, pk):
        return self.update(request, pk=pk)

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
    



class AuthorApi(
    generics.GenericAPIView,
    mixins.CreateModelMixin, 
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

    def post(self, request):
        return self.create(request)
    
    def get(self, request, pk):
        return self.retrieve(request, pk=pk)

    def put(self, request, pk):
        return self.update(request, pk=pk)

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
    

class LoanApi(viewsets.ModelViewSet):
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer
    
    


    
