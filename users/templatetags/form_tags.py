from django import template
register = template.Library()

@register.filter(name='add_class')
def add_class(bound_field, css_class):
    """
    Usage: {{ form.field|add_class:"form-control" }}
    """
    try:
        return bound_field.as_widget(attrs={'class': css_class})
    except Exception:
        return bound_field
