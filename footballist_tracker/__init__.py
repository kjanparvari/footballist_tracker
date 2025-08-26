"""Football player tracking with SAM and CSRT."""

__all__ = ["PlayerTracker", "TeamAwareTracker"]


def __getattr__(name):
    if name in __all__:
        from footballist_tracker.tracker import PlayerTracker, TeamAwareTracker

        return {
            "PlayerTracker": PlayerTracker,
            "TeamAwareTracker": TeamAwareTracker,
        }[name]

    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
