import django_filters
from .models import Post


class PostFilters(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name='title', 
                                      lookup_expr='iexact')
    post_id = django_filters.RangeFilter(field_name='post_id')

    class Meta:
        model = Post
        fields = ['title', 'post_id']