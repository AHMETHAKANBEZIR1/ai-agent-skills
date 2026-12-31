# Adding or updating a skill

Keep the domain workflow and its invocation, output and permission rules intact. Include proactive guidance in both the skill and the self-contained prompt. Use the shared wording in [scripts/advisory.py](scripts/advisory.py). Add one specific example connecting a warning sign to a decision and a concrete check or mitigation.

1. Create skills/SLUG/SKILL.md and standalone/SLUG.prompt.md with main headings. Embed any required reference material in the prompt.
2. Run the following command once, replacing the slug and quoted example with your own.

    python scripts/advisory.py --add SLUG "If trial starts rise but renewals fall, compare cohorts before increasing spend."

3. Check a flawed premise, an ordinary short request and an unverified outcome. Expect a justified correction, a concise answer and a clear distinction between evidence and uncertainty respectively. Preserve fixed output formats.
4. Update README.md and run the repository check before publishing.

    python scripts/advisory.py

The check detects missing pairs, missing or changed standard text and inconsistent decision examples. It cannot establish how a particular model will behave.
