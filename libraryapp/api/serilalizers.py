from rest_framework import serializers
from libraryapp.models import Book, Author, Loan


class AuthorSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Author
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer()
    
    class Meta:

        model = Book
        fields = '__all__'


class LoanSerializer(serializers.ModelSerializer):
    book = BookSerializer()
    class Meta:
        model = Loan
        fields = '__all__'