# yourapp/templatetags/custom_tags.py
from django import template
import json

register = template.Library()

@register.filter
def pluck(queryset, key):
    return json.dumps([item.get(key) for item in queryset])
