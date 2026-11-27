from django import template

register = template.Library()


@register.inclusion_tag("ads/breadcrumbs.html")
def breadcrumbs(current_item, current_url, category=None, ad=None):
    """Render breadcrumbs navigation."""
    crumbs = [{"name": "Главная", "url": "/"}]

    if category:
        crumbs.append({"name": category.name, "url": "/"})

    if ad:
        crumbs.append({"name": ad.title, "url": ad.get_absolute_url()})

    if current_item:
        crumbs.append({"name": current_item, "url": current_url})

    return {"crumbs": crumbs}
