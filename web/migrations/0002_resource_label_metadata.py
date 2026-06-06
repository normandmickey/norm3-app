from django.db import migrations, models


RESOURCE_SEEDS = [
    ('inventory', 'Inventory item', 'Inventory', 'Inventory', 'Track and manage inventory from one focused list view.'),
    ('jobs', 'Job', 'Jobs', 'Jobs', 'Track and manage jobs from one focused list view.'),
    ('tasks', 'Task', 'Tasks', 'Tasks', 'Track and manage tasks from one focused list view.'),
    ('clients', 'Client', 'Clients', 'Clients', 'Track and manage clients from one focused list view.'),
]

FIELD_SEEDS = [
    ('inventory', 'name', 'Name'),
    ('inventory', 'sku', 'SKU'),
    ('inventory', 'quantity', 'Quantity'),
    ('inventory', 'location', 'Location'),
    ('inventory', 'status', 'Status'),
    ('inventory', 'notes', 'Notes'),
    ('jobs', 'title', 'Title'),
    ('jobs', 'client', 'Client'),
    ('jobs', 'owner', 'Owner'),
    ('jobs', 'due_date', 'Due date'),
    ('jobs', 'status', 'Status'),
    ('jobs', 'notes', 'Notes'),
    ('tasks', 'title', 'Title'),
    ('tasks', 'job', 'Job'),
    ('tasks', 'assignee', 'Assignee'),
    ('tasks', 'due_date', 'Due date'),
    ('tasks', 'is_complete', 'Complete'),
    ('tasks', 'notes', 'Notes'),
    ('clients', 'name', 'Name'),
    ('clients', 'primary_contact', 'Primary contact'),
    ('clients', 'email', 'Email'),
    ('clients', 'status', 'Status'),
    ('clients', 'in_progress', 'In progress'),
    ('clients', 'notes', 'Notes'),
]


def seed_labels(apps, schema_editor):
    ResourceLabel = apps.get_model('web', 'ResourceLabel')
    ResourceFieldLabel = apps.get_model('web', 'ResourceFieldLabel')
    for key, singular, plural, nav, description in RESOURCE_SEEDS:
        ResourceLabel.objects.update_or_create(
            key=key,
            defaults={
                'singular_label': singular,
                'plural_label': plural,
                'nav_label': nav,
                'description': description,
            },
        )
    for resource_key, field_key, label in FIELD_SEEDS:
        ResourceFieldLabel.objects.update_or_create(
            resource_key=resource_key,
            field_key=field_key,
            defaults={'label': label},
        )


class Migration(migrations.Migration):

    dependencies = [
        ('web', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='ResourceLabel',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('key', models.SlugField(max_length=80, unique=True)),
                ('singular_label', models.CharField(max_length=120)),
                ('plural_label', models.CharField(max_length=120)),
                ('nav_label', models.CharField(blank=True, max_length=120)),
                ('description', models.CharField(blank=True, max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={'ordering': ['key']},
        ),
        migrations.CreateModel(
            name='ResourceFieldLabel',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('resource_key', models.SlugField(max_length=80)),
                ('field_key', models.SlugField(max_length=80)),
                ('label', models.CharField(max_length=120)),
                ('help_text', models.CharField(blank=True, max_length=255)),
                ('placeholder', models.CharField(blank=True, max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={'ordering': ['resource_key', 'field_key'], 'unique_together': {('resource_key', 'field_key')}},
        ),
        migrations.RunPython(seed_labels, migrations.RunPython.noop),
    ]
