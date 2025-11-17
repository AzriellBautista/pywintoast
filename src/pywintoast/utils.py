import subprocess
import sys
from tempfile import (
    NamedTemporaryFile,
)
from warnings import (
    warn,
)
from xml.etree import (
    ElementTree as ET,
)

from .templates import (
    ToastTemplate,
)

POWERSHELL_SCRIPT = """\
& {\
param([string] $XmlPath, [string] $App);\
$XmlStr = Get-Content -LiteralPath $XmlPath -Raw -Encoding UTF8;\
$ToastNotificationManager = [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime];\
$ToastNotification = [Windows.UI.Notifications.ToastNotification, Windows.UI.Notifications, ContentType = WindowsRuntime];\
$XmlDocument = [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime]::New();\
$XmlDocument.LoadXml($XmlStr);\
$Toast = New-Object $ToastNotification $XmlDocument;\
$ToastNotificationManager::CreateToastNotifier($App).Show($Toast);\
}\
"""


def _call_powershell_toast(
    *,
    xml: str,
    app: str | None = None,
):
    """Save XML to a temporary file and display toast via PowerShell."""
    if app is None:
        app = sys.executable

    try:
        # https://docs.python.org/3.12/library/tempfile.html#tempfile.NamedTemporaryFile
        # For Windows, set delete=True but delete_on_close=False
        with NamedTemporaryFile(
            mode="w+t",
            encoding="utf-8",
            suffix=".xml",
            dir=".",
            delete=True,
            delete_on_close=False,
        ) as tmp:
            tmp.write(xml)
            tmp.flush()

            proc = subprocess.run(
                [
                    "powershell",
                    *("-Command", POWERSHELL_SCRIPT),
                    *("-XmlPath", f"'{tmp.name}'"),
                    *("-App", f"'{app}'"),
                ],
                check=False,
            )

        return proc.returncode

    except Exception:
        return -1


def _create_toast_from_xml(
    xml: str,
    *,
    app: str | None = None,
):
    # Refer to https://msdn.microsoft.com/en-us/library/BR230849 for creating
    # toast notification XML.
    return _call_powershell_toast(xml=xml, app=app)


def _create_toast_from_template(
    template: ToastTemplate,
    /,
    *,
    app: str | None = None,
    **kwargs,
):
    root = template.xml()

    if duration := kwargs.get("duration", "short"):
        root.set("duration", duration)

    binding = root.find(".//binding")
    # Update <text> elements
    for text_elem in binding.findall("text"):  # pyright: ignore[reportOptionalMemberAccess]
        tid = text_elem.get("id")
        new_text = kwargs.get(f"text{tid}")
        if new_text is not None:
            text_elem.text = new_text

    # Update <image> if present
    image = binding.find("image")  # pyright: ignore[reportOptionalMemberAccess]
    if image is not None:
        src = kwargs.get("image_src")
        alt = kwargs.get("image_alt")
        if src:
            image.set("src", src)
        if alt:
            image.set("alt", alt)

    # Add <progress> if present
    if any(k.startswith("progress") for k in kwargs):
        warn(
            "Toast template changed to `ToastGeneric` after providing progress kwargs; "
            "app must be a valid executable for notification to be shown."
        )

        image.set("placement", "hero")  # pyright: ignore[reportOptionalMemberAccess]

        binding.set("template", "ToastGeneric")  # pyright: ignore[reportOptionalMemberAccess]

        progress_title = kwargs.get("progress_title", " ")
        progress_status = kwargs.get("progress_status", " ")
        progress_value = kwargs.get("progress_value", "indeterminate")
        progress_value_override = kwargs.get("progress_value_override", " ")

        progress = ET.Element("progress")

        if progress_title:
            progress.set("title", progress_title)
        if progress_status:
            progress.set("status", progress_status)
        if progress_value:
            progress.set("value", str(progress_value))
        if progress_value_override:
            progress.set("valueStringOverride", progress_value_override)

        binding.append(progress)  # pyright: ignore[reportOptionalMemberAccess]

    # Add <audio> if present
    audio_src = kwargs.get("audio_src")
    audio_loop = kwargs.get("audio_loop")
    audio_silent = kwargs.get("audio_silent")

    if any([audio_src, audio_loop, audio_silent]):
        audio = ET.Element("audio")

        if audio_src:
            audio.set("src", audio_src)

        if audio_loop:
            audio.set("loop", "true")

        if audio_silent:
            audio.set("silent", "true")

        root.append(audio)

    # Convert XML back to string
    xml_str = ET.tostring(root, encoding="unicode")

    return _call_powershell_toast(xml=xml_str, app=app)
