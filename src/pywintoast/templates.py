from enum import StrEnum
from xml.etree import ElementTree as ET

# Toast Notification Templates
# https://learn.microsoft.com/en-us/previous-versions/windows/apps/hh761494(v=win.10)

TOASTIMAGEANDTEXT01_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastImageAndText01">
            <image id="1" src="image1" alt="image1"/>
            <text id="1">bodyText</text>
        </binding>
    </visual>
</toast>
"""

TOASTIMAGEANDTEXT02_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastImageAndText02">
            <image id="1" src="image1" alt="image1"/>
            <text id="1">headlineText</text>
            <text id="2">bodyText</text>
        </binding>
    </visual>
</toast>
"""

TOASTIMAGEANDTEXT03_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastImageAndText03">
            <image id="1" src="image1" alt="image1"/>
            <text id="1">headlineText</text>
            <text id="2">bodyText</text>
        </binding>
    </visual>
</toast>
"""

TOASTIMAGEANDTEXT04_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastImageAndText04">
            <image id="1" src="image1" alt="image1"/>
            <text id="1">headlineText</text>
            <text id="2">bodyText1</text>
            <text id="3">bodyText2</text>
        </binding>
    </visual>
</toast>
"""

TOASTTEXT01_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastText01">
            <text id="1">bodyText</text>
        </binding>
    </visual>
</toast>
"""

TOASTTEXT02_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastText02">
            <text id="1">headlineText</text>
            <text id="2">bodyText</text>
        </binding>
    </visual>
</toast>
"""

TOASTTEXT03_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastText03">
            <text id="1">headlineText</text>
            <text id="2">bodyText</text>
        </binding>
    </visual>
</toast>
"""

TOASTTEXT04_TEMPLATE = """
<toast>
    <visual>
        <binding template="ToastText04">
            <text id="1">headlineText</text>
            <text id="2">bodyText1</text>
            <text id="3">bodyText2</text>
        </binding>
    </visual>
</toast>
"""


class ToastTemplate(StrEnum):
    """
    Specifies the template to use in a toast notification.
    Based on: https://msdn.microsoft.com/en-us/library/BR208660
    """

    ToastImageAndText01 = TOASTIMAGEANDTEXT01_TEMPLATE
    ToastImageAndText02 = TOASTIMAGEANDTEXT02_TEMPLATE
    ToastImageAndText03 = TOASTIMAGEANDTEXT03_TEMPLATE
    ToastImageAndText04 = TOASTIMAGEANDTEXT04_TEMPLATE
    ToastText01 = TOASTTEXT01_TEMPLATE
    ToastText02 = TOASTTEXT02_TEMPLATE
    ToastText03 = TOASTTEXT03_TEMPLATE
    ToastText04 = TOASTTEXT04_TEMPLATE
    ToastGeneric = "<toast></toast>"

    def xml(self) -> ET.Element:
        return ET.fromstring(self.value)
