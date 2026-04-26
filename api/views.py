from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, RetrieveAPIView
from .models import Book, Category
from .serializers import BookSerializer, CategorySerializer, CategoryDetailSerializer
from drf_spectacular.utils import extend_schema, extend_schema_view

# === Представления для книг ===
@extend_schema(
    summary="Получение списка книг",
    description="Этот эндпоинт позволяет получить список всех книг в базе данных. "
                "Вы также можете добавить новую книгу с помощью POST-запроса.",
    responses={200: BookSerializer(many=True)}
)
class BookListCreateAPIView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


@extend_schema(
    summary="Работа с конкретной книгой",
    description="Позволяет получить информацию о книге, обновить её данные или удалить.",
    responses={
        200: BookSerializer,
        204: None
    }
)
class BookDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    
# === Представления для категорий (новые) ===
@extend_schema(
    summary="Получение списка категорий",
    description="Возвращает список всех категорий без вложенных книг. "
                "Позволяет создать новую категорию через POST-запрос.",
    responses={200: CategorySerializer(many=True)}
)
class CategoryListCreateAPIView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


@extend_schema(
    summary="Работа с конкретной категорией",
    description="Позволяет получить, обновить или удалить категорию. "
                "Для получения категории с вложенными книгами используйте эндпоинт `/categories/{id}/detail/`",
    responses={200: CategorySerializer, 204: None}
)
class CategoryRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


@extend_schema_view(
    get=extend_schema(
        summary="Детальная информация о категории",
        description="Возвращает категорию со списком всех книг, входящих в неё, "
                    "а также количество книг в категории.",
        responses={200: CategoryDetailSerializer}
    )
)
class CategoryDetailView(RetrieveAPIView):
    """Представление для получения категории с вложенными книгами"""
    queryset = Category.objects.prefetch_related('books')
    serializer_class = CategoryDetailSerializer