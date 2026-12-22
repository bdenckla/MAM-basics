EXPLANATIONS = {
    ("(mer)+(ole)",): "oleh veyored on the same letter",  # translit-ok: short code
    (
        "(ole),(mer)",  # translit-ok: short code
    ): "oleh veyored across letters of the same atom",
    (
        "(ole)-(mer)",  # translit-ok: short code
    ): "oleh veyored across atoms of the same chanted word",
    ("(ole) (mer)",): "oleh veyored across chanted words",  # translit-ok: short code
}


# The oleh-yored page's description on MAM-with-doc's FOI index.
INDEX_DESCRIPTION = " ".join(
    (
        "oleh-weyored, grouped by where its oleh and yored are: on one letter, in one",
        "atom, in one chanted word, or in separate chanted words",
    )
)


OVERALL_EXPLANATION = (
    " ".join(
        (
            "This page groups examples of oleh veyored, the paired poetic accent",
            "pattern formed by oleh followed by yored.",
        )
    ),
    " ".join(
        (
            "The labels summarize how the pair is distributed: on the same letter,",
            "across letters of one atom, across atoms of one chanted word, or across",
            "separate chanted words.",
        )
    ),
)
