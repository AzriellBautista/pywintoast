from typing import (
    Literal,
    NotRequired,
    TypedDict,
    Unpack,
    overload,
)

from .templates import (
    ToastTemplate,
)

__all__ = [
    "ToastTemplate",
    "create_toast",
]

# https://msdn.microsoft.com/en-us/library/hh761492(v=win.10)
# https://msdn.microsoft.com/en-us/library/BR230842
ToastAudioSrc = Literal[
    "ms-winsoundevent:Notification.Default",
    "ms-winsoundevent:Notification.IM",
    "ms-winsoundevent:Notification.Mail",
    "ms-winsoundevent:Notification.Reminder",
    "ms-winsoundevent:Notification.SMS",
    "ms-winsoundevent:Notification.Looping.Alarm",
    "ms-winsoundevent:Notification.Looping.Alarm2",
    "ms-winsoundevent:Notification.Looping.Alarm3",
    "ms-winsoundevent:Notification.Looping.Alarm4",
    "ms-winsoundevent:Notification.Looping.Alarm5",
    "ms-winsoundevent:Notification.Looping.Alarm6",
    "ms-winsoundevent:Notification.Looping.Alarm7",
    "ms-winsoundevent:Notification.Looping.Alarm8",
    "ms-winsoundevent:Notification.Looping.Alarm9",
    "ms-winsoundevent:Notification.Looping.Alarm10",
    "ms-winsoundevent:Notification.Looping.Call",
    "ms-winsoundevent:Notification.Looping.Call2",
    "ms-winsoundevent:Notification.Looping.Call3",
    "ms-winsoundevent:Notification.Looping.Call4",
    "ms-winsoundevent:Notification.Looping.Call5",
    "ms-winsoundevent:Notification.Looping.Call6",
    "ms-winsoundevent:Notification.Looping.Call7",
    "ms-winsoundevent:Notification.Looping.Call8",
    "ms-winsoundevent:Notification.Looping.Call9",
    "ms-winsoundevent:Notification.Looping.Call10",
]

class ToastExtraKwargs(TypedDict):
    # duration
    duration: NotRequired[Literal["short", "long"]]
    # audio
    audio_src: NotRequired[ToastAudioSrc]
    audio_loop: NotRequired[bool]
    audio_silent: NotRequired[bool]
    # progress
    progress_title: NotRequired[str]
    progress_status: NotRequired[str]
    progress_value: NotRequired[float | Literal["indeterminate"]]
    progress_value_override: NotRequired[str]

@overload
def create_toast(
    template: Literal[ToastTemplate.ToastGeneric] = ToastTemplate.ToastGeneric,
    *,
    app: str | None = None,
    xml: str,
) -> int: ...
@overload
def create_toast(
    template: Literal[ToastTemplate.ToastText01] = ToastTemplate.ToastText01,
    *,
    app: str | None = None,
    text1: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    A single string wrapped across a maximum of three lines of text.
    """
    ...

@overload
def create_toast(
    template: Literal[ToastTemplate.ToastText02] = ToastTemplate.ToastText02,
    *,
    app: str | None = None,
    text1: str,
    text2: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    One string of bold text on the first line, one string of regular text
    wrapped across the second and third lines.
    """
    ...

@overload
def create_toast(
    template: Literal[ToastTemplate.ToastText03] = ToastTemplate.ToastText03,
    *,
    app: str | None = None,
    text1: str,
    text2: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    One string of bold text wrapped across the first and second lines, one
    string of regular text on the third line.
    """
    ...

@overload
def create_toast(
    template: Literal[ToastTemplate.ToastText04] = ToastTemplate.ToastText04,
    *,
    app: str | None = None,
    text1: str,
    text2: str,
    text3: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    One string of bold text on the first line, one string of regular text on the
    second line, one string of regular text on the third line.
    """
    ...

@overload
def create_toast(
    template: Literal[
        ToastTemplate.ToastImageAndText01
    ] = ToastTemplate.ToastImageAndText01,
    *,
    app: str | None = None,
    image_src: str,
    image_alt: str,
    text1: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    An image and a single string wrapped across a maximum of three lines of text.
    """
    ...

@overload
def create_toast(
    template: Literal[
        ToastTemplate.ToastImageAndText02
    ] = ToastTemplate.ToastImageAndText02,
    *,
    app: str | None = None,
    image_src: str,
    image_alt: str,
    text1: str,
    text2: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    An image, one string of bold text on the first line, one string of regular
    text wrapped across the second and third lines.
    """
    ...

@overload
def create_toast(
    template: Literal[
        ToastTemplate.ToastImageAndText03
    ] = ToastTemplate.ToastImageAndText03,
    *,
    app: str | None = None,
    image_src: str,
    image_alt: str,
    text1: str,
    text2: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    An image, one string of bold text wrapped across the first two lines, one
    string of regular text on the third line.
    """
    ...

@overload
def create_toast(
    template: Literal[
        ToastTemplate.ToastImageAndText04
    ] = ToastTemplate.ToastImageAndText04,
    *,
    app: str | None = None,
    image_src: str,
    image_alt: str,
    text1: str,
    text2: str,
    text3: str,
    **kwargs: Unpack[ToastExtraKwargs],
) -> int:
    """
    An image, one string of bold text on the first line, one string of regular
    text on the second line, one string of regular text on the third line.
    """
    ...
