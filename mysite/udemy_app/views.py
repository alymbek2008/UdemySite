from rest_framework import viewsets, generics, permissions
from .serializers import (UserProfileSerializer, CategorySerializer, SubCategorySerializer,
                          CourseListSerializer, CourseDetailListSerializer, LessonSerializer, AssignmentSerializer, SolveAssignmentSerializer,
                          ExamListSerializer,ExamDetailSerializer, QuestionSerializer, VariantsSerializer, ReviewSerializer,
                          CartItemSerializer, FavouriteItemSerializer, FavoriteSerializer, CertificateSerializer)

from .models import (UserProfile, Category, SubCategory, Course, Lesson,
                    Assignment, SolveAssignment, Exam, Question, Variants, Review,
                    Cart, CartItem, FavouriteItem, Favorite, Certificate)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filter import CourseFilter
from .pagination import CourseResultsSetPagination
from .premissions import CheckTeacher, CheckUserStaus

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CourseListViewSet(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['course_name']
    ordering_filters = ['price', 'created_at']
    filterset_class = CourseFilter
    pagination_class = CourseResultsSetPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CourseDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseDetailListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckUserStaus]

class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SolveAssignmentViewSet(viewsets.ModelViewSet):
    queryset = SolveAssignment.objects.all()
    serializer_class = SolveAssignmentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ExamListViewSet(generics.ListCreateAPIView):
    queryset = Exam.objects.all()
    serializer_class = ExamListSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ExamDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Exam.objects.all()
    serializer_class = ExamDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckTeacher]

class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class VariantsViewSet(viewsets.ModelViewSet):
    queryset = Variants.objects.all()
    serializer_class = VariantsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavouriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavouriteItem.objects.all()
    serializer_class = FavouriteItemSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CertificateViewSet(viewsets.ModelViewSet):
    queryset = Certificate.objects.all()
    serializer_class = CertificateSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
