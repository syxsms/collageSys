from .models import SiteInfo, SidebarLink

def site_info_and_sidebar(request):
    site_info = SiteInfo.objects.first()
    sidebar_links = SidebarLink.objects.all()
    return {
        'site_info': site_info,
        'sidebar_links': sidebar_links,
    }
