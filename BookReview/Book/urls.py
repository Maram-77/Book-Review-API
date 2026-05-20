from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    RegisterView, ChangePasswordView,
    BookListView, BookDetailView,
    ReviewCreateView, BookReviewsView, ReviewUpdateDeleteView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='auth_register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),

    path('books/', BookListView.as_view(), name='book_list'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book_detail'),

    path('books/<int:book_id>/reviews/', ReviewCreateView.as_view(), name='review_create'),
    path('books/<int:book_id>/all-reviews/', BookReviewsView.as_view(), name='book_reviews_list'),
    path('reviews/<int:pk>/', ReviewUpdateDeleteView.as_view(), name='review_update_delete'),
]