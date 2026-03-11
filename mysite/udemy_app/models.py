from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

USER_ROLE = (
('teacher', 'teacher'),
('student', 'student'),
)

class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(validators=[MinValueValidator(16), MaxValueValidator(65)], default=16)
    phone_number = PhoneNumberField(region='KG', default='996')

    status = models.CharField(max_length=10, choices=USER_ROLE, default='student')
    def __str__(self):
        return self.username

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    sub_category = models.CharField(max_length=32)
    def __str__(self):
        return self.sub_category

class Course(models.Model):
    course_name = models.CharField(max_length=32)
    course_image = models.ImageField(upload_to='course_images')
    description = models.TextField(null=True, blank=True)
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    LEVEL_TYPE = (
    ('now', 'now'),
    ('sredni', 'sredni'),
    ('profi','profi'),
    )
    level = models.CharField(max_length=15, choices=LEVEL_TYPE)
    price = models.PositiveSmallIntegerField(null=True, blank=True)
    teacher = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons_course')
    lesson_name = models.CharField(max_length=32)
    video = models.FileField(upload_to='video_lessons/', null=True, blank=True)
    video_url = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.lesson_name

class Assignment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    due_date = models.DateField()

    def __str__(self):
        return self.title

class SolveAssignment(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    solve_text = models.TextField(null=True, blank=True)
    solve_file = models.FileField(null=True, blank=True)

    def __str__(self):
        return f'{self.student}'

class Exam(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=64)
    passing_score = models.PositiveSmallIntegerField(default=0)
    duration = models.TimeField()

    def __str__(self):
        return self.title


class Question(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='question')
    title = models.CharField(max_length=100)
    def __str__(self):
        return self.title


class Variants(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='variants')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    VARIANT_TYPE = (
    ('A', 'A'),
    ('B', 'B'),
    ('C', 'C'),
    ('D', 'D'),
    )
    variant_type = models.CharField(max_length=1, choices=VARIANT_TYPE)
    variant = models.CharField(max_length=100, choices=VARIANT_TYPE)

    def __str__(self):
        return f'{self.variant_type}: {self.variant}'

class Certificate(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    certificate = models.FileField(upload_to='certificates_f/', null=True, blank=True)
    issued_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.course}: {self.student}'

class Review(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.TextField(null=True, blank=True)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)

    def __str__(self):
        return f'{self.course}: {self.student}'

class Cart(models.Model):
    student = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.student}'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.cart}'

class Favorite(models.Model):
    student = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.student}'

class FavouriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.favorite}'


