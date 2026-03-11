from django import template
from django.templatetags.static import static
from django.utils.html import conditional_escape, format_html
from django.utils.safestring import mark_safe

register = template.Library()


@register.simple_tag
def bootstrap_css():
    return format_html(
        '<link rel="stylesheet" href="{}">',
        static('css/bootstrap.min.css'),
    )


@register.simple_tag
def bootstrap_button(button_type='button', content='Submit'):
    return format_html(
        '<button class="btn btn-primary" type="{}">{}</button>',
        button_type,
        content,
    )


@register.simple_tag
def bootstrap_form(form):
    rows = []
    for field in form:
        errors = ''.join(
            f'<div class="invalid-feedback d-block">{conditional_escape(error)}</div>'
            for error in field.errors
        )
        help_text = (
            format_html(
                '<div class="form-text">{}</div>',
                field.help_text,
            )
            if field.help_text else ''
        )
        rows.append(format_html(
            '<div class="mb-3">{}{}{}</div>',
            field.label_tag(),
            field,
            mark_safe(errors + str(help_text)),
        ))
    hidden_fields = ''.join(str(field) for field in form.hidden_fields())
    return mark_safe(hidden_fields + ''.join(str(row) for row in rows))
