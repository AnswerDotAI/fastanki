r"""Anki flashcard tools for spaced repetition. Direct sqlite and AnkiWeb sync, with no Anki app needed.

Creating flashcards for a user: MUST read `doc(fastanki.guidance)`.

- one-call helpers (`fastanki.core`, re-exported here); collection changes and `add_media` files stay local until `sync()` pushes to AnkiWeb
- lower-level: `fastanki.collection` (`Collection`, `FASTANKI_DIR`), `fastanki.schema` (schema-18 sqlite, `unicase`), `fastanki.syncer` (`SyncServer`), `fastanki.media` (`Media`)
- importing allows `fastanki.*` in pyskills sandboxes (e.g. `safepyrun`)
"""

from fastanki.core import *
from pyskills import allow

__all__ = ['add_fb_card', 'add_cloze_card', 'add_card', 'add_media', 'find_notes', 'find_note_ids', 'find_cards', 'find_card_ids', 'get_note', 'del_note', 'update_fb_note', 'sync']

allow({'fastanki.*': ...})
