from rest_framework import serializers
from .models import Book, Category

class BookSerializer(serializers.ModelSerializer):
    # Для вывода названия категории вместо ID (опционально)
    category_name = serializers.ReadOnlyField(source='category.name', read_only=True)

    class Meta:
        model = Book
        fields = '__all__'
        extra_kwargs = {
            'title': {'help_text': 'Название книги'},
            'author': {'help_text': 'Автор книги'},
            'published_date': {'help_text': 'Дата публикации (формат YYYY-MM-DD)'},
            'isbn': {'help_text': 'Уникальный ISBN номер книги'},
            'page_count': {'help_text': 'Количество страниц'},
            'cover': {'help_text': 'Ссылка на изображение обложки'},
            'category': {'help_text': 'ID категории книги'},
        }


class CategorySerializer(serializers.ModelSerializer):
    """Базовый сериализатор для категорий (без вложенных книг)"""
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']


class CategoryDetailSerializer(serializers.ModelSerializer):
    """Детальный сериализатор с вложенными книгами"""
    books = BookSerializer(many=True, read_only=True)
    books_count = serializers.IntegerField(source='books.count', read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'books_count', 'books']