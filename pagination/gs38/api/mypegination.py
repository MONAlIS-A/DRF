from rest_framework.pagination import PageNumberPagination

class MyPagination(PageNumberPagination):
    page_size = 5  # Default page size
    page_query_param = 'p'  # URL parameter for the page number
    page_size_query_param = 'size'  # URL parameter for the page size
    max_page_size = 7  # Maximum limit for page size
    last_page_strings = 'end'  # String to access the last page