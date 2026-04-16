from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='QuizSubmission',
            fields=[
                ('id',           models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name',         models.CharField(max_length=120)),
                ('phone',        models.CharField(db_index=True, max_length=30)),
                ('vibe',         models.CharField(choices=[('netflix', 'Netflix & Chill'), ('adventure', 'Adventure Mode'), ('family', 'Family Dinner')], max_length=20)),
                ('spice',        models.CharField(choices=[('mild', 'Mild & Mellow'), ('medium', 'Medium — Just Right'), ('hot', 'Desi Hot 🔥')], max_length=20)),
                ('mood',         models.CharField(choices=[('rice', 'Rice Heaven'), ('bbq', 'BBQ & Grill'), ('curry', 'Curry Lover')], max_length=20)),
                ('result_key',   models.CharField(max_length=40)),
                ('result_title', models.CharField(max_length=80)),
                ('submitted_at', models.DateTimeField(auto_now_add=True, db_index=True)),
            ],
            options={
                'verbose_name':        'Quiz Submission',
                'verbose_name_plural': 'Quiz Submissions',
                'ordering':            ['-submitted_at'],
            },
        ),
    ]
