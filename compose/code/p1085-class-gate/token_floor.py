"""p1085 — the control validator, written because THIS pass's own negative control was defective.

The fleet seals "unpronounceable invented strings" as negative controls and publishes the rule
"any non-zero means the channel is noisy and every count is suspect". On this plane the control
`vru xochimilco cabover` returned 1, and the rule was WRONG TWICE OVER:

  1. The CONTROL was defective, not the channel. `xochimilco` is a borough of Mexico City
     (33,088 code hits alone) and `cabover` is a truck cab configuration AND half of "Cabo
     Verde" (28,160 hits alone). Two of three tokens were real words and one was ON-PLANE
     automotive vocabulary. A control token must be shown unattested BEFORE it is sealed.
  2. The surviving hit was an ENUMERATION CORPUS: `cirosantilli/expired-domain-names-by-day-2021`,
     path `03/20/11`, 36,373 B of 2,000 domain names. `vru` matched inside "Chavruta",
     `cabover` inside "comescaboverde" (Cabo Verde). A wordlist matches any real token, so a hit
     inside one says nothing about the channel.

The channel floor itself is real: `zzqxwvjkbplmgh` returns 0.

Corollary measured on the same plane: a four-letter acronym matches BASE64. `BSIS` returns
2,781,184 hits globally, and its only two hits inside `autoware_universe` are inside base64
image data in an SVG (`...KpBsisBv...`). Acronym counts are not evidence of subject matter.
"""

ENUMERATION_MARKERS = (
    "expired-domain", "domain-names", "wordlist", "dictionary", "wordlists", "rockyou",
    "top-1m", "alexa", "names-dataset", "corpus", "ngram", "scrabble", "anagram",
)
MIN_CONTROL_LEN = 8


def validate_control(token, attested_count):
    """Refuse a control token that the corpus already attests. Raises, never warns.

    `attested_count` is the token's OWN code-search count, measured alone.
    """
    if len(token) < MIN_CONTROL_LEN:
        raise ValueError(f"control {token!r} too short: a short token matches as a substring")
    if attested_count > 0:
        raise ValueError(
            f"control {token!r} is ATTESTED ({attested_count} hits) - it is a real word "
            "somewhere and cannot serve as a negative control"
        )
    return True


def control_verdict(total_hits, hit_repos):
    """Interpret a non-zero control. Returns (verdict, reason) - never a bare boolean."""
    if total_hits == 0:
        return "CLEAN", "floor holds"
    enum = [r for r in hit_repos if any(m in r.lower() for m in ENUMERATION_MARKERS)]
    if enum and len(enum) == len(hit_repos):
        return "CORPUS-ARTEFACT", (
            f"every hit is inside an enumeration corpus ({', '.join(enum)}); a wordlist matches "
            "any real token, so this says nothing about the channel"
        )
    return "CHANNEL-SUSPECT", "non-zero outside any enumeration corpus: counts in this pass are suspect"
