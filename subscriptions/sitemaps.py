from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from providers.models import ServiceProvider

class StaticViewSitemap(Sitemap):
    priority = 1.0
    changefreq = 'weekly'

    def items(self):
        return ['home', 'pricing', 'compare_plans', 'upgrade_to_pro']

    def location(self, item):
        return reverse(item)

class ProviderSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return ServiceProvider.objects.exclude('seo_title', 'meta_description', 'meta_keywords', 
                                             'canonical_url', 'robots_meta', 'google_analytics_id', 
                                             'google_tag_manager_id').filter(is_active=True)

    def location(self, obj):
        return obj.get_absolute_url() if hasattr(obj, 'get_absolute_url') else f"/provider/{obj.pk}/"
