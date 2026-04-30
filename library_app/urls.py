from django.urls import path

from library_app import views

urlpatterns = [
    path("",views.BookListView.as_view(),name="book-list"),
    path("signup/",views.SignupView.as_view(),name="signup"),
    path("book-detail/<int:pk>/",views.BookDetailView.as_view(),name="book-detail"),
    path("borrow-book/<int:pk>/",views.BorrowBookView.as_view(),name="borrow-book"),
    path("my-borrowed-books/",views.MyBorrowedBooksView.as_view(),name="my-borrowed-books"),
    path("return-book/<int:pk>/",views.ReturnBookView.as_view(),name="return")
]
