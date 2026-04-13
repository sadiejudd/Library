from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='author')
    publication_date = models.DateField()

    def __str__(self):
        return self.title

class Loan(models.Model):
    borrower = models.CharField(max_length=100)
    loan_date = models.DateField(auto_now_add=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.book} - Borrowed by: {self.borrower}"


