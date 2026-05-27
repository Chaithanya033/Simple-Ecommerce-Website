from django.contrib import admin
from .models import Product, CustomUser, Order,Wishlist, OrderItem, Cart

# Register your models here.
admin.site.register(Product)
admin.site.register(CustomUser)
admin.site.register(Cart)
admin.site.register(Wishlist)

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price', 'total_price')
    list_filter = ('order',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'order_date', 'total_amount', 'status', 'payment_method', 'tracking_id')
    list_filter = ('status', 'order_date', 'payment_method')
    search_fields = ('user__username', 'tracking_id', 'id')
    readonly_fields = ('order_date',)

    fieldsets = (
        ('Order Information', {
            'fields': ('user', 'order_date', 'total_amount', 'payment_method')
        }),
        ('Shipping Details', {
            'fields': ('shipping_address', 'phone_number')
        }),
        ('Order Status & Tracking', {
            'fields': ('status', 'tracking_id', 'tracking_details')
        }),
    )
