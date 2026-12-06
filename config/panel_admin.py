from unfold.sites import UnfoldAdminSite


class PanelAdminSite(UnfoldAdminSite):
    site_header = "Panel de gestión"
    site_title = "Fuerza Norte"
    index_title = "Resumen del gimnasio"


panel_site = PanelAdminSite(name="panel")

# Comparte los formularios y permisos configurados en el admin técnico.
for modelo, admin_model in tuple(__import__("django.contrib.admin", fromlist=["site"]).site._registry.items()):
    panel_site.register(modelo, admin_model.__class__)
