from .models import Category, SubCategory
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class ProductTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(SubCategory)
class ProductTranslationOptions(TranslationOptions):
    fields = ('sub_category',)