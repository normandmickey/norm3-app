from django.urls import reverse

from .models import ResourceFieldLabel, ResourceLabel

RESOURCE_DEFAULTS = {
    'inventory': {
        'singular_label': 'Inventory item',
        'plural_label': 'Inventory',
        'nav_label': 'Inventory',
        'description': 'Track and manage inventory from one focused list view.',
        'list_url_name': 'inventory_list',
    },
    'jobs': {
        'singular_label': 'Job',
        'plural_label': 'Jobs',
        'nav_label': 'Jobs',
        'description': 'Track and manage jobs from one focused list view.',
        'list_url_name': 'job_list',
    },
    'tasks': {
        'singular_label': 'Task',
        'plural_label': 'Tasks',
        'nav_label': 'Tasks',
        'description': 'Track and manage tasks from one focused list view.',
        'list_url_name': 'task_list',
    },
    'clients': {
        'singular_label': 'Client',
        'plural_label': 'Clients',
        'nav_label': 'Clients',
        'description': 'Track and manage clients from one focused list view.',
        'list_url_name': 'client_list',
    },
}

FIELD_DEFAULTS = {
    'inventory': {
        'name': {'label': 'Name'},
        'sku': {'label': 'SKU'},
        'quantity': {'label': 'Quantity'},
        'location': {'label': 'Location'},
        'status': {'label': 'Status'},
        'notes': {'label': 'Notes'},
    },
    'jobs': {
        'title': {'label': 'Title'},
        'client': {'label': 'Client'},
        'owner': {'label': 'Owner'},
        'due_date': {'label': 'Due date'},
        'status': {'label': 'Status'},
        'notes': {'label': 'Notes'},
    },
    'tasks': {
        'title': {'label': 'Title'},
        'job': {'label': 'Job'},
        'assignee': {'label': 'Assignee'},
        'due_date': {'label': 'Due date'},
        'is_complete': {'label': 'Complete'},
        'notes': {'label': 'Notes'},
    },
    'clients': {
        'name': {'label': 'Name'},
        'primary_contact': {'label': 'Primary contact'},
        'email': {'label': 'Email'},
        'status': {'label': 'Status'},
        'in_progress': {'label': 'In progress'},
        'notes': {'label': 'Notes'},
    },
}

RESOURCE_ORDER = ['inventory', 'jobs', 'tasks', 'clients']


def get_resource_ui(resource_key: str) -> dict:
    defaults = RESOURCE_DEFAULTS[resource_key]
    record = ResourceLabel.objects.filter(key=resource_key).first()
    resource = {'key': resource_key, **defaults}
    if record:
        resource.update(
            singular_label=record.singular_label or defaults['singular_label'],
            plural_label=record.plural_label or defaults['plural_label'],
            nav_label=record.nav_label or defaults['nav_label'],
            description=record.description or defaults['description'],
        )
    resource['list_href'] = reverse(resource['list_url_name'])
    return resource


def get_field_ui(resource_key: str) -> dict:
    merged = {key: value.copy() for key, value in FIELD_DEFAULTS.get(resource_key, {}).items()}
    for record in ResourceFieldLabel.objects.filter(resource_key=resource_key).order_by('field_key'):
        current = merged.setdefault(record.field_key, {})
        if record.label:
            current['label'] = record.label
        if record.help_text:
            current['help_text'] = record.help_text
        if record.placeholder:
            current['placeholder'] = record.placeholder
    return merged


def get_table_columns(resource_key: str, field_keys: list[str]) -> list[dict]:
    field_ui = get_field_ui(resource_key)
    return [
        {
            'key': field_key,
            'label': field_ui.get(field_key, {}).get('label', field_key.replace('_', ' ').title()),
        }
        for field_key in field_keys
    ]


def apply_field_ui(resource_key: str, fields: dict) -> None:
    field_ui = get_field_ui(resource_key)
    for field_key, config in field_ui.items():
        field = fields.get(field_key)
        if not field:
            continue
        if config.get('label'):
            field.label = config['label']
        if config.get('help_text'):
            field.help_text = config['help_text']
        if config.get('placeholder'):
            field.widget.attrs['placeholder'] = config['placeholder']


def get_navigation_resources() -> list[dict]:
    return [get_resource_ui(resource_key) for resource_key in RESOURCE_ORDER]
