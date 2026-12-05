import dataclasses


@dataclasses.dataclass(frozen=True)
class Append:
    value: str


@dataclasses.dataclass(frozen=True)
class Multiply:
    value: str


@dataclasses.dataclass(frozen=True)
class Divide:
    value: str


@dataclasses.dataclass(frozen=True)
class Replace:
    value_a: str
    value_b: str


@dataclasses.dataclass(frozen=True)
class Octal: ...


@dataclasses.dataclass(frozen=True)
class Bksp: ...


type Button = Append | Multiply | Divide | Replace | Octal | Bksp


def parse_button(button_string: str) -> Button:
    if len(button_string) == 1:
        return Append(value=button_string)
    elif len(button_string) == 2:
        if button_string[0] == "*":
            return Multiply(value=button_string[1])
        else:
            return Divide(value=button_string[1])
    elif len(button_string) == 3:
        return Octal()
    else:
        assert len(button_string) == 4, f"button is length {len(button_string)}"
        if button_string == "bksp":
            return Bksp()
        # ok since input only has single digit numbers
        return Replace(button_string[0], button_string[3])


def press_button(button: Button, display: str) -> str:
    match button:
        case Append(v):
            if display == "0":
                return v
            return display + v
        case Multiply(v):
            return str(int(display) * int(v))
        case Divide(v):
            return str(int(display) // int(v))
        case Replace(value_a, value_b):
            return display.replace(value_a, value_b)
        case Octal():
            return str(oct(int(display))[2:])
        case Bksp():
            if len(display) == 1:
                return "0"
            return display[: len(display) - 1]
