from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product

        fields = "__all__"

    def validate_price(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than 0."
            )

        return value

    def validate_stock_quantity(self, value):

        if value < 0:
            raise serializers.ValidationError(
                "Stock Quantity cannot be negative."
            )

        return value

    def validate_product_name(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "Product Name cannot be empty."
            )

        return value