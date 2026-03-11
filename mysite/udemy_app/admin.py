from django.contrib import admin
from .models import (UserProfile, Category, SubCategory, Course, Lesson,
                    Assignment, SolveAssignment, Exam, Question, Variants, Review,
                    Cart, CartItem, FavouriteItem, Favorite, Certificate)
from modeltranslation.admin import TranslationAdmin

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline,]

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1

class ExamAdmin(admin.ModelAdmin):
    inlines = [QuestionInline,]

admin.site.register(UserProfile)
admin.site.register(Course, CourseAdmin)
admin.site.register(Assignment)
admin.site.register(SolveAssignment)
admin.site.register(Exam, ExamAdmin)
admin.site.register(Variants)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(FavouriteItem)
admin.site.register(Favorite)
admin.site.register(Certificate)


@admin.register(SubCategory, Category)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }