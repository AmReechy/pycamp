from rest_framework import viewsets, permissions

from .models import Resource
from .serializers import ResourceSerializer


class ResourceViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Public, read-only endpoint for the Resources page.

    New resources are only ever added by an admin through the Django admin
    site (/admin/) - there is no public "create" endpoint, so students can
    browse but never post resources themselves.
    """
    serializer_class = ResourceSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Resource.objects.filter(is_published=True)
        resource_type = self.request.query_params.get("type")
        if resource_type:
            queryset = queryset.filter(resource_type=resource_type.upper())
        return queryset
