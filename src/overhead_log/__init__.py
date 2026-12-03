from overhead_log.level import BaseLevel, LoguruLevel, StdLevel

try:
    import loguru  # noqa: F401

    from overhead_log.level import LoguruLevel as Level
except ImportError:
    from overhead_log.level import StdLevel as Level


__all__ = [
    "BaseLevel",
    "Level",
    "LoguruLevel",
    "StdLevel",
]
