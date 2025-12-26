from rest_framework.pagination import LimitOffsetPagination

class MyLimitPagination(LimitOffsetPagination):
    default_limit = 3
    max_limit = 5
    limit_query_param = 'mylimit'
    offset_query_param = 'myoffset'
