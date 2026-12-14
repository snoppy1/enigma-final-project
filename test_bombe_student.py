"""My own tests for the phase 2 Bombe simulator."""

import unittest

from bombe_starter_simplified import (
    BombeSimulator, CandidateChecker, CribMenu, _assign, crib_alignments, normalize,
)
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')
CRIB = 'WETTERVORHERSAGE'
INTERCEPT_A = 'CLLRHUOGSYSDBJNMEBPBEVSGHYBSB'
INTERCEPT_B = 'PBFOFEPATRCLANWUMDYLLECSCMBTU'


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib(self):
        # empty crib is not allowed, and a crib longer than the message fits nowhere
        with self.assertRaises(ValueError):
            BombeSimulator('ABCDEF', '123 !')
        self.assertEqual(crib_alignments('ABC', 'ABCDEF'), [])
        # offset 1 has A over A, so the menu must refuse it
        with self.assertRaises(ValueError):
            CribMenu('QAXD', 'AB', 1)

    def test_contradiction_is_rejected(self):
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        menu = attack.menu(0)
        # E <-> N is the right guess at PRA, E <-> A is not
        good = attack.propagate(menu, ORDER, 'PRA', 'E', 'N')
        self.assertEqual(good['pairs'], ('AT', 'EN', 'RS'))
        with self.assertRaises(ValueError):
            attack.propagate(menu, ORDER, 'PRA', 'E', 'A')
        # a letter cannot be plugged to two different partners
        mapping = {}
        _assign(mapping, 'A', 'B')
        with self.assertRaises(ValueError):
            _assign(mapping, 'A', 'C')

    def test_too_many_pairs_is_rejected(self):
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, 'PRA', 'E', 'N', max_pairs=2)

    def test_short_crib_gives_several_candidates(self):
        # a 2 letter crib is not enough to find one key (false positives)
        ciphertext = make_machine(positions='MCK').process_text('WETTERVORHERSAGE')
        attack = BombeSimulator(ciphertext, 'WE')
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=[0])
        self.assertIn((ORDER, 'MCK', 0), matches)
        self.assertGreater(len(matches), 1)

    def test_intercept_a_is_unique(self):
        attack = BombeSimulator(INTERCEPT_A, CRIB)
        self.assertEqual(attack.search_no_plugboard(orders=[ORDER], offsets=[0]),
                         [(ORDER, 'MCK', 0)])
        full = CandidateChecker(INTERCEPT_A, CRIB, 0).check(ORDER, 'MCK')
        self.assertTrue(full['matches_crib'])
        self.assertEqual(full['plaintext'], 'WETTERVORHERSAGEFOLGTAMMORGEN')

    def test_intercept_b_partial_stop_and_full_check(self):
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        stops = attack.run_menu(attack.menu(0), ORDER, ['AAA', 'PRA', 'ZZZ'])
        self.assertEqual(len(stops), 1)
        stop = stops[0]
        self.assertEqual(stop['positions'], 'PRA')
        self.assertEqual(stop['pairs'], ('AT', 'EN', 'RS'))
        self.assertEqual(stop['unresolved_edges'], 3)  # only a partial stop
        checker = CandidateChecker(INTERCEPT_B, CRIB, 0)
        self.assertTrue(checker.check(ORDER, 'PRA', stop['pairs'])['matches_crib'])
        # partial wiring from a wrong window does not match
        self.assertFalse(checker.check(ORDER, 'AAA', stop['pairs'])['matches_crib'])

    def test_checker_needs_the_whole_plugboard(self):
        checker = CandidateChecker(INTERCEPT_B, CRIB, 0)
        # only one of the three pairs: the crib does not match
        self.assertFalse(checker.check(ORDER, 'PRA', ('EN',))['matches_crib'])

    def test_normalize(self):
        self.assertEqual(normalize('Wetter, vor 12!'), 'WETTERVOR')


if __name__ == '__main__':
    unittest.main()
