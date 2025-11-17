from pathlib import (
    Path,
)

from pywintoast import (
    ToastTemplate,
    create_toast,
)


def main():
    create_toast(
        ToastTemplate.ToastImageAndText03,
        image_src=Path("./examples/windows.jpg").absolute().as_uri(),
        image_alt="An image",
        text1="Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do "
        "eiusmod tempor incididunt ut labore et dolore magna aliqua.",
        text2="Ut enim ad minim veniam, quis nostrud exercitation ullamco "
        "laboris nisi ut aliquip ex ea commodo consequat.",
    )


if __name__ == "__main__":
    main()
