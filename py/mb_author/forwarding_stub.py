"""A page at an old address of this site that sends its reader on to where the page now is.

The stub carries its target in the four places that the stubs of py/redirect_stubs/stubs.py
do: a canonical link, a meta refresh, a script, and a visible link.  Its target is relative,
the page having moved within this site (mb_cmn/site_links.py), so
py/check_html_syntax_and_sanity.py resolves the visible link.  Its title and sentence follow
this site's other moved-page stub, the one that py/author_misc/tsinnorit_and_oleh_on_ivs.py
writes.
"""

import html
import json
from pathlib import Path

from mb_cmn import provenance, site_links

_TEMPLATE = """<!doctype html>
<!-- {comment} -->
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="canonical" href="{href}">
<meta http-equiv="refresh" content="0; url={href}">
<script>
location.replace({href_js});
</script>
</head>
<body>
<p>This page has moved to <a href="{href}">a different location</a>.</p>
</body>
</html>
"""


def write(
    deploy_root: Path, old_page: str, title: str, target: str, generator: str
) -> str:
    """Write the stub at ``old_page`` that sends its reader on to ``target``, and return its path.

    Both are paths below ``deploy_root``, and ``title`` is the title of the target.  The script
    keeps the incoming query and fragment, unless ``target`` names a place of its own within its
    page, as ``mam-intro/ch3.html#foundations`` does.  ``generator`` is the calling module's
    ``__file__``, for the stub's comment.
    """
    href = site_links.site_href(old_page, target)
    incoming = "" if "#" in target else " + location.search + location.hash"
    path = deploy_root / old_page
    path.write_text(
        _TEMPLATE.format(
            comment=provenance.generated_html_comment(generator),
            title=html.escape(f"Redirect for {title}"),
            href=html.escape(href),
            href_js=json.dumps(href) + incoming,
        ),
        encoding="utf-8",
        newline="\n",
    )
    return str(path)
