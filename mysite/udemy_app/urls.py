from django.urls import include, path
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryViewSet, SubCategoryViewSet, CourseDetailViewSet, CourseListViewSet,
                    LessonViewSet, AssignmentViewSet, SolveAssignmentViewSet, ExamListViewSet, ExamDetailViewSet, QuestionViewSet,
                    VariantsViewSet, ReviewViewSet, CartViewSet, CartItemViewSet, CertificateViewSet,
                    FavoriteViewSet, FavouriteItemViewSet,)

router = routers.SimpleRouter()

router.register(r'users_profile', UserProfileViewSet, basename='user-profile')
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'sub_category', SubCategoryViewSet, basename='sub-category')
router.register(r'lesson', LessonViewSet, basename='lesson')
router.register(r'assignment', AssignmentViewSet, basename='assignment')
router.register(r'solveAssignment', SolveAssignmentViewSet, basename='solve-assignment')
router.register(r'question', QuestionViewSet, basename='question')
router.register(r'variants', VariantsViewSet, basename='variants')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cartItem', CartItemViewSet, basename='cartItem')
router.register(r'favorite', FavoriteViewSet, basename='favorite')
router.register(r'favourite_Item',  FavouriteItemViewSet, basename='favourite_Item')
router.register(r'certificate', CertificateViewSet, basename='certificate')

urlpatterns = [
    path('',include(router.urls)),


    path('course/', CourseListViewSet.as_view(), name='course-list'),
    path('course/<int:pk>/', CourseDetailViewSet.as_view(), name='course-detail' ),

    path('exam/', ExamListViewSet.as_view(), name = 'exam-list'),
    path('exam/<int:pk>/', ExamDetailViewSet.as_view(), name = 'exam-detail'),
]