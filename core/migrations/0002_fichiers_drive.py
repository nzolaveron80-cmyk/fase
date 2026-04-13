from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.RenameField(
            model_name="batexercice",
            old_name="fichier",
            new_name="lien_drive",
        ),
        migrations.AlterField(
            model_name="batexercice",
            name="lien_drive",
            field=models.URLField(
                help_text="Lien de partage Google Drive du document (accès « toute personne disposant du lien »).",
                max_length=500,
                verbose_name="lien Google Drive",
            ),
        ),
        migrations.RenameField(
            model_name="archiveitem",
            old_name="fichier",
            new_name="lien_drive",
        ),
        migrations.AlterField(
            model_name="archiveitem",
            name="lien_drive",
            field=models.URLField(
                blank=True,
                help_text="Lien de partage Google Drive du document (accès « toute personne disposant du lien »).",
                max_length=500,
                verbose_name="lien Google Drive",
            ),
        ),
    ]
