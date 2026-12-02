from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='اسم الفئة')),
                ('slug', models.SlugField(unique=True)),
                ('description', models.TextField(blank=True, verbose_name='الوصف')),
                ('icon', models.CharField(default='✨', max_length=10)),
            ],
            options={'verbose_name': 'Category', 'verbose_name_plural': 'Categories', 'ordering': ['name']},
        ),
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='اسم المنتج')),
                ('description', models.TextField(verbose_name='الوصف')),
                ('price', models.DecimalField(decimal_places=2, max_digits=8, verbose_name='السعر')),
                ('image_url', models.URLField(blank=True, max_length=500, verbose_name='رابط الصورة')),
                ('is_featured', models.BooleanField(default=False, verbose_name='مميز')),
                ('is_new', models.BooleanField(default=False, verbose_name='جديد')),
                ('is_bestseller', models.BooleanField(default=False, verbose_name='الأكثر مبيعاً')),
                ('rating', models.DecimalField(decimal_places=1, default=4.5, max_digits=3, verbose_name='التقييم')),
                ('reviews_count', models.PositiveIntegerField(default=0, verbose_name='عدد المراجعات')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='products', to='shop.category', verbose_name='الفئة')),
            ],
            options={'ordering': ['-is_featured', '-created_at']},
        ),
    ]
