"""Estimate body-line divisions in the lost parts of Jeremiah's torn leaf."""

from dataclasses import dataclass
from functools import cache
from itertools import accumulate
from statistics import median

_MAQAF = "\N{HEBREW PUNCTUATION MAQAF}"
# About a quarter of a column, as on the surviving indented lines.
SECTION_SPACE = 4


@dataclass(frozen=True)
class SectionFit:
    indented: bool
    blank: bool
    setumah_line: int
    petuhah_line: int
    ends: tuple[int | None, ...]
    error: float


class LineFit:
    """Use consonant count plus half a unit for each inter-atom space."""

    def __init__(self, atoms):
        self._spaces = tuple(0 if _MAQAF in atom.suffix else 0.5 for atom in atoms)
        self._widths = tuple(
            accumulate(
                (
                    len(atom.consonants) + space
                    for atom, space in zip(atoms, self._spaces)
                ),
                initial=0,
            )
        )

    def width(self, start, end):
        return self._widths[end] - self._widths[start] - self._spaces[end - 1]

    def run(self, start, end, count):
        """Fit ordinary lines over a lost run whose endpoints are anchored."""
        target = self.width(start, end) / count
        return self._fit(start, end, count, target)[1]

    def _fit(
        self, start, end, count, target, *, inline=None, indent=False, ending=None
    ):
        """Minimize squared deviations from target in a fixed number of lines."""

        @cache
        def best(first, remaining):
            if remaining == 0:
                return (0, ()) if first == end else (float("inf"), ())
            candidates = []
            stops = (end,) if remaining == 1 else range(first + 1, end - remaining + 2)
            for stop in stops:
                if stop <= first or stop == inline:
                    continue
                width = self.width(first, stop)
                if inline is not None and first < inline < stop:
                    width += SECTION_SPACE
                if indent and first == start:
                    width += SECTION_SPACE
                error = (width - target) ** 2
                if stop == end and ending == "setumah":
                    error = max(0, width - target) ** 2
                if stop == end and ending == "petuhah":
                    if width > target - SECTION_SPACE:
                        continue
                    error = 0
                later_error, later = best(stop, remaining - 1)
                candidates.append((error + later_error, (stop, *later)))
            return min(candidates, default=(float("inf"), ()))

        return best(start, count)

    def section_fits(self, start, setumah, petuhah, end, count, observed):
        """Fit all four layouts, counting any blank among the fixed ruled lines."""
        target = median(self.width(first, stop) for first, stop in observed)
        fits = {}
        for indented, blank in (
            (True, False),
            (True, True),
            (False, False),
            (False, True),
        ):
            candidates = []
            for before_open in range(1, count - int(blank)):
                blanks = (None,) if blank else ()
                right_error, right = self._fit(
                    petuhah, end, count - before_open - len(blanks), target
                )
                ending = None if blank else "petuhah"
                for before_closed in range(1, before_open) if indented else (0,):
                    if indented:
                        left_error, left = self._fit(
                            start, setumah, before_closed, target, ending="setumah"
                        )
                        mid_error, middle = self._fit(
                            setumah,
                            petuhah,
                            before_open - before_closed,
                            target,
                            indent=True,
                            ending=ending,
                        )
                    else:
                        left_error, left = 0, ()
                        mid_error, middle = self._fit(
                            start,
                            petuhah,
                            before_open,
                            target,
                            inline=setumah,
                            ending=ending,
                        )
                    error = left_error + mid_error + right_error
                    if len(left + middle + right + blanks) != count:
                        continue
                    ends = left + middle + blanks + right
                    setumah_line = 1 + sum(stop <= setumah for stop in left + middle)
                    candidates.append(
                        SectionFit(
                            indented,
                            blank,
                            setumah_line,
                            before_open + len(blanks) + 1,
                            ends,
                            error,
                        )
                    )
            fits[indented, blank] = min(candidates, key=lambda result: result.error)
        return target, fits
