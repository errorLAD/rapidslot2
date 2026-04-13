from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    priority = 1.0
    changefreq = 'weekly'

    def items(self):
        return ['home', 'pricing', 'compare_plans', 'upgrade_to_pro']

    def location(self, item):
        return reverse(item)
