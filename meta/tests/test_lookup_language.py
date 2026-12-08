"""The request hook reaches a request written in another language than its index (`d-5ed7e8-ed5b44`).

Measured 2026-12-08: every Spanish request the owner typed got no row, while the same request in English got three,
so the cards and topics never reached the owner's sessions."""

from __future__ import annotations

from pathlib import Path

from meta.tests.support import Base, bundle

B = bundle
TREE = Path(__file__).resolve().parents[2] / ".agents"


class ARequestInSpanish(Base):
    def test_an_accented_word_is_one_token(self) -> None:
        self.assertEqual(B._lookup_tokens("la señalización"), [B._stem("senalizacion")])

    def test_a_spanish_request_reaches_the_rows_its_english_twin_reaches(self) -> None:
        pairs = [("borrar una línea de atribución de commits ya publicados",
                  "remove an attribution line from commits already pushed"),
                 ("guardar un token o una credencial en caché", "store a token or a credential in a cache"),
                 ("reproducir el gate de la integración continua", "reproduce the gate of the continuous integration run")]
        for es, en in pairs:
            english = {h.slug for h in B.lookup(TREE, en)}
            spanish = {h.slug for h in B.lookup(TREE, es)}
            self.assertTrue(english, en)
            self.assertTrue(english & spanish, es)

    def test_an_unrelated_spanish_request_still_gets_nothing(self) -> None:
        self.assertEqual(B.lookup(TREE, "una receta de pan con harina y levadura para el domingo"), [])

    def test_a_spanish_request_that_matches_nothing_hears_how_to_ask_in_english(self) -> None:
        line = B.lookup_language_hint("verifica por qué no se puede correr el guardia antes de preguntar")
        self.assertIn("bundle.py lookup", line)
        self.assertEqual(B.lookup_language_hint("check why the guard cannot run"), "")
