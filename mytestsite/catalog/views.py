from django.http import Http404
from django.shortcuts import render
from .models import Book, BookInstance, Author, Genre
from django.views import generic

# Create your views here.
def index(request):
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()

    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    num_authors = Author.objects.count()
    genre_list = Genre.objects.all()

    context = {
        'num_books': num_books,
        'num_instances': num_instances,
        'num_instances_available': num_instances_available,
        'num_authors': num_authors,
        'genre_list': genre_list,
    }

    return render(request=request, template_name='index.html', context=context)

class BookListView(generic.ListView):
    model = Book
    context_object_name = 'book_list'

    template_name = './books/books_list.html'

    def get_queryset(self):
        return Book.objects.filter(title__icontains='law')[:5]
    
    def get_context_data(self, **kwargs):
        context = super(BookListView, self).get_context_data(**kwargs)
        context['data'] = 'data'
        return context
    
class BookDetailView(generic.DetailView):
    model = Book

    def book_detail_view(request, primary_key):
        try:
            book = Book.objects.get(pk=primary_key)
        except Book.DoesNotExist:
            raise Http404('Book does not exist')
        
        return render(request=request, template_name='./books/book_detail.html', context={'book':book})

class AuthorListView(generic.ListView):
    model =  Author
    context_object_name = 'author_list'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["data"] = 'data'
        return context
    
    def get_queryset(self):
        return Author.objects.all()
    
class AuthorDetailView(generic.DetailView):
    model = Author

    def author_detail_view(request, primary_key):
        try:
            author = Author.objects.get(primary_key)
        except:
            raise Http404('Author does not exist')
        
        return render(request=request, template_name='./authors/author-detail.html', context={'author':author})
    

