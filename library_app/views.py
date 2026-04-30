from datetime import date, timedelta

from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView,ListView,DetailView,View
from django.contrib.auth import login
from library_app.forms import SignupForm
from library_app.models import Book, Borrow
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone

# Create your views here.
class SignupView(CreateView):
    template_name = "registration/signup.html"
    form_class = SignupForm
    success_url = reverse_lazy("book-list")

    def form_valid(self, form):
        user = form.save()
        login(self.request,user)
        return redirect(self.success_url)
    
class BookListView(ListView):
    model = Book
    template_name = "book_list.html"
    context_object_name = "books"

    def get_queryset(self):
        queryset = Book.objects.all().order_by("-created_at")
        
        query = self.request.GET.get("q")

        if query:
            queryset = queryset.filter(
                Q(title__icontains=query)|
                Q(author__icontains=query)
            )
        return queryset
    
class BookDetailView(DetailView):
    model = Book
    template_name = "book_detail.html"
    context_object_name = "book"

class BorrowBookView(LoginRequiredMixin,View):
    def get(self,request,pk):
        borrowed_book = get_object_or_404(Book,pk=pk)

        weekly = timezone.now() + timedelta(days=7)

        if not borrowed_book.is_available:
            return redirect("book-list")
        
        Borrow.objects.create(user=self.request.user,book=borrowed_book,
                              due_date = weekly)

        borrowed_book.is_available = False
        borrowed_book.save()
        return redirect("my-borrowed-books")
    
class MyBorrowedBooksView(LoginRequiredMixin,ListView):
    model = Borrow
    template_name = "my_borrowed_books.html"
    context_object_name = "borrowedbooks"

    def get_queryset(self):
        return Borrow.objects.filter(user=self.request.user).order_by("-borrowed_date")
    
class ReturnBookView(LoginRequiredMixin,View):
    def get(self,request,pk):
        returned_book = get_object_or_404(Borrow,pk=pk,user=self.request.user)

        if returned_book.returned_date:
            return redirect("my-borrowed-books")

        returned_book.returned_date = date.today()
        returned_book.save()

        returned_book.book.is_available = True
        returned_book.book.save()

        return redirect("my-borrowed-books")
    
