"""ackit - Batman: Arkham City (PC) audio toolkit.

Library layers (low -> high):
  formats   wad, pack, bnk (soundbanks), upk + lzo (UE3 packages), wem, ogg, bits, codebooks, wwvorbis,
            allocsize, builder, convert, known_setups
  audio     audio (load/convert/decode), encoder (PCM -> game WEM), fx (effects for replacements)
  game      paths, game (install discovery), catalog + classify (names/categories/characters),
            inject (WAD writing), originals (store), workspace (apply/revert), modpack (share)
  tools     cli (`ackit` command), verify/ (offline self-check, in-game test on Windows)
"""
__version__ = "3.4.0"
