from rest_framework import serializers
from .models import (UserProfile, Category, SubCategory, Course, Lesson,
                    Assignment, SolveAssignment, Exam, Question, Variants, Review,
                    Cart, CartItem, FavouriteItem, Favorite, Certificate)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'lesson_name', 'video', 'video_url']


class SubCategorySerializer(serializers.ModelSerializer):
    category = CategorySerializer()


    class Meta:
        model = SubCategory
        fields = ['id', 'sub_category', 'category']

class CourseListSerializer(serializers.ModelSerializer):
    sub_category = SubCategorySerializer()
    class Meta:
        model = Course
        fields = ['id', 'sub_category', 'course_name', 'course_image', 'price',
                  'description', 'level',]

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_name',]

class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'

class SolveAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SolveAssignment
        fields = '__all__'

class VariantsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Variants
        fields = ['variant_type', 'variant']

class QuestionSerializer(serializers.ModelSerializer):
    variants = VariantsSerializer(read_only=True, many=True)
    class Meta:
        model = Question
        fields = ['id', 'title', 'variants']

class ExamListSerializer(serializers.ModelSerializer):
    course = CourseListSerializer()
    class Meta:
        model = Exam
        fields = ['id', 'title', 'passing_score', 'duration', 'course']

class ExamDetailSerializer(serializers.ModelSerializer):
    course = CourseListSerializer()
    question = QuestionSerializer(read_only=True, many=True)
    class Meta:
        model = Exam
        fields = ['id', 'title', 'passing_score', 'duration', 'course', 'question']


class ReviewSerializer(serializers.ModelSerializer):
    student = UserProfileSerializer()
    class Meta:
        model = Review
        fields = ['id', 'student', 'comment', 'rating']

class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'

class FavouriteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavouriteItem
        fields = '__all__'

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'

class CourseDetailListSerializer(serializers.ModelSerializer):
    sub_category = SubCategorySerializer()
    teacher = UserProfileSerializer()
    lessons_course = LessonSerializer(read_only=True, many = True)
    reviews = ReviewSerializer(read_only=True, many = True)
    class Meta:
        model = Course
        fields = ['id', 'sub_category', 'course_name', 'course_image', 'price',
                  'description', 'level', 'teacher', 'created_at',
                  'updated_at', 'lessons_course', 'reviews']
