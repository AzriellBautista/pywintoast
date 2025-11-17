from .templates import (
    ToastTemplate,
)
from .utils import (
    _create_toast_from_template,
    _create_toast_from_xml,
)

__all__ = [
    "ToastTemplate",
    "create_toast",
]


def create_toast(
    template: ToastTemplate = ToastTemplate.ToastGeneric,
    *,
    app: str | None = None,
    **kwargs,
) -> int:
    if not isinstance(template, ToastTemplate):
        raise TypeError(
            f"Expected `ToastTemplate` type, got `{type(template).__name__}`"
        )

    if template is ToastTemplate.ToastGeneric:
        xml = kwargs.get("xml")
        if not xml:
            raise ValueError(
                "When `template=ToastTemplate.ToastGeneric`, you must pass `xml='<toast>...</toast>'`"
            )
        return _create_toast_from_xml(xml=xml, app=app)

    else:
        return _create_toast_from_template(template, app=app, **kwargs)
