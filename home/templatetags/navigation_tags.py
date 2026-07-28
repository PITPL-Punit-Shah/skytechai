from wagtail.models import Page
from django import template
from home.models import ServicesIndexPage

register = template.Library()


@register.simple_tag
def get_service_pages():
    try:
        service_index = ServicesIndexPage.objects.live().public().first()

        if not service_index:
            return []

        return (
            service_index.get_children()
            .live()
            .public()
            .specific()
            .order_by("path")
        )

    except ServicesIndexPage.DoesNotExist:
        return []