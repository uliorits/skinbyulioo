from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

class ProductPagination(PageNumberPagination):
    # The number of items per page by default
    page_size = 10

    # Allows the client to override page size with ?page_size=...
    page_size_query_param = 'page_size'

    # Maximum number of items per page allowed
    max_page_size = 20

    def get_paginated_response(self, data):
        """
        Customize the response format of paginated data.
        """
        return Response({
            'links': {
                'next': self.get_next_link(),
                'previous': self.get_previous_link()
            },
            'total_products': self.page.paginator.count,
            'total_pages': self.page.paginator.num_pages,
            'current_page': self.page.number,
            'results_per_page': self.get_page_size(self.request),
            'results': data
        })
