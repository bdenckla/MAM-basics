"""The appendices of the English edition of MAM's introduction, facing their Hebrew.

Their text is in in/mam-intro-edition/, and this module only names the page, because the name of
a page's module is the name of the page.
"""

from mam_intro import chapter_page


def gen_html_file():
    """Write the page and return its path."""
    return chapter_page.write(__file__, "appendices")
