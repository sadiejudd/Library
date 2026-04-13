from rest_framework import serializers
from libraryapp.models import Book, Author, Loan


class AuthorSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Author
        fields = '__all__'

    def create(self, validated_data):
        author_data = validated_data.pop('author')
        
     
        author, created = Author.objects.get_or_create(**author_data)
      
        book = Book.objects.create(author=author, **validated_data)
        return book

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer()

    class Meta:
        model = Book
        fields = '__all__'

    def create(self, validated_data):
        author_data = validated_data.pop('author')
        author, created = Author.objects.get_or_create(**author_data)
        book = Book.objects.create(author=author, **validated_data)
        return book

    def update(self, instance, validated_data):
        author_data = validated_data.pop('author', None)

        if author_data:
            author, created = Author.objects.get_or_create(**author_data)
            instance.author = author

        instance.title = validated_data.get('title', instance.title)
        instance.publication_date = validated_data.get(
            'publication_date',
            instance.publication_date
        )

        instance.save()
        return instance


class LoanSerializer(serializers.ModelSerializer):
    book = BookSerializer()
    class Meta:
        model = Loan
        fields = '__all__'