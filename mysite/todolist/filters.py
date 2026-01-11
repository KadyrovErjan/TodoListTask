from django_filters.rest_framework import FilterSet
from .models import Task

class TaskFilters(FilterSet):
    class Meta:
        model = Task
        fields = {
            'completed': ['exact'],
        }

