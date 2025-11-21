from django.contrib import admin
from django.utils.html import format_html
from . models import Category, Product

# Register your models here.
admin.site.site_header='beautyweb Adminstration'
admin.site.site_title='beautyweb'
admin.site.index_title='Adminstration Panel'

@admin.register(Category)
class AdminCategory(admin.ModelAdmin):
    list_display=('cat_name', 'about_cat')

@admin.register(Product)
class AdminProduct(admin.ModelAdmin):
    def prd_image(self, obj):
        return format_html('<img src="{}" width="60" height="60" >'.format(obj.image.url))
    
    list_display=('name','prd_image', 'price', 'brand', 'category')