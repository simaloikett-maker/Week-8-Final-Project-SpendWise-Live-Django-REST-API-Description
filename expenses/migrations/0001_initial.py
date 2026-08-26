from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.CreateModel(
        name="Expense",
        fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("amount", models.DecimalField(decimal_places=2, max_digits=12)),
            ("description", models.CharField(max_length=200)),
            ("category", models.CharField(choices=[("food", "Food"), ("transport", "Transport"), ("rent", "Rent"), ("entertainment", "Entertainment"), ("utilities", "Utilities"), ("other", "Other")], max_length=20)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("owner", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="expenses", to=settings.AUTH_USER_MODEL)),
        ],
        options={"ordering": ["-created_at"], "indexes": [models.Index(fields=["owner", "category"], name="expenses_owner__category_6a0a45_idx"), models.Index(fields=["owner", "created_at"], name="expenses_owner__created_at_23b18a_idx")]},
    )]
