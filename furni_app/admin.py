from django.contrib import admin

from furni_app.models import Modern, Explore, Choose, Help, Popular, Testimonial, BlogPost, Shop, Team, Item, Product, \
    About


class AboutAdmin(admin.ModelAdmin):
    fields = ['image', 'title', 'description']
    list_display = ['title','description']
    list_filter = ['title', 'description']
    search_fields = ['title']
    list_editable = ['description']

class ShopAdmin(admin.ModelAdmin):
    fields = ['price','name','image']
    list_display = ['name','price']
    list_filter = ['name']
    search_fields = ['name','price']
    list_editable = ['price']
# Register your models here.
admin.site.register(Modern)
admin.site.register(Explore)
admin.site.register(Choose)
admin.site.register(Help)
admin.site.register(Popular)
admin.site.register(Testimonial)
admin.site.register(BlogPost)
admin.site.register(Shop, ShopAdmin)
admin.site.register(Team)
admin.site.register(Item)
admin.site.register(Product)
admin.site.register(About, AboutAdmin)
