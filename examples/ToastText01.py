from pywintoast import (
    ToastTemplate,
    create_toast,
)


def main():
    create_toast(
        ToastTemplate.ToastText01,
        text1="Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do "
        "eiusmod tempor incididunt ut labore et dolore magna aliqua.",
    )


if __name__ == "__main__":
    main()
