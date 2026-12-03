import logging
from argparse import Action, ArgumentParser, _ArgumentGroup
from collections.abc import Iterable
from enum import IntEnum
from typing import Any

DEFAULT_LEVEL: int = logging.INFO
DESCRIPTION: str = ""


class _BaseLevel(IntEnum):
    def __init__(self, *_):
        if self.name not in self._value2member_map_:
            self._value2member_map_[self.name] = self
        if self.name.lower() not in self._value2member_map_:
            self._value2member_map_[self.name.lower()] = self

    @classmethod
    def parse(cls, value: str):
        try:
            obj = cls(int(value))
        except ValueError:
            obj = cls[value.upper()]
        return obj

    @classmethod
    def add_argument(
        cls,
        parser: ArgumentParser | _ArgumentGroup,
        flags: Iterable[str] = ("-ll", "--log-level"),
        default: Any = DEFAULT_LEVEL,
        help: str | None = DESCRIPTION,
        **kwargs,
    ) -> Action:
        kwargs["type"] = cls.parse
        return parser.add_argument(
            *flags,
            default=default,
            help=help,
            **kwargs,
        )

    @classmethod
    def field(cls, **kwargs):
        raise ImportError("Install pydantic to use this method.")


try:
    from pydantic import AliasChoices, Field

    DEFAULT_ALIAS = AliasChoices("log_level", "ll")

    class BaseLevel(_BaseLevel):
        @classmethod
        def field(
            cls,
            default=DEFAULT_LEVEL,
            validation_alias=DEFAULT_ALIAS,
            description=DESCRIPTION,
            **kwargs,
        ):
            return Field(
                default=default,
                validation_alias=validation_alias,
                description=description,
                **kwargs,
            )
except ImportError:
    DEFAULT_ALIAS = None
    BaseLevel = _BaseLevel  # pyright: ignore[reportAssignmentType]


class StdLevel(BaseLevel):
    CRITICAL = logging.CRITICAL
    ERROR = logging.ERROR
    WARNING = logging.WARNING
    WARN = WARNING
    INFO = logging.INFO
    DEBUG = logging.DEBUG
    ALL = logging.NOTSET


class LoguruLevel(BaseLevel):
    CRITICAL = logging.CRITICAL
    ERROR = logging.ERROR
    WARNING = logging.WARNING
    WARN = WARNING
    INFO = logging.INFO
    DEBUG = logging.DEBUG
    TRACE = 5
    ALL = logging.NOTSET
