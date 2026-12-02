from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم الفئة")
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, verbose_name="الوصف")
    icon = models.CharField(max_length=10, default='✨')

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم المنتج")
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE,
        related_name='products', verbose_name="الفئة"
    )
    description = models.TextField(verbose_name="الوصف")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="السعر")
    image_url = models.URLField(max_length=500, blank=True, verbose_name="رابط الصورة")
    is_featured = models.BooleanField(default=False, verbose_name="مميز")
    is_new = models.BooleanField(default=False, verbose_name="جديد")
    is_bestseller = models.BooleanField(default=False, verbose_name="الأكثر مبيعاً")
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.5, verbose_name="التقييم")
    reviews_count = models.PositiveIntegerField(default=0, verbose_name="عدد المراجعات")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.name

    def rating_range(self):
        return range(int(self.rating))

    def stars_full(self):
        return int(self.rating)

    def has_half_star(self):
        return (self.rating - int(self.rating)) >= 0.5
