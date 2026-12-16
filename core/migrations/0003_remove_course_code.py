from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_fichiers_drive"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="course",
            options={"ordering": ["promotion", "semestre", "titre"]},
        ),
        migrations.RemoveField(
            model_name="course",
            name="code",
        ),
    ]
