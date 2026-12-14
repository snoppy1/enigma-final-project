"""My own tests for the simplified Enigma simulator (enigma.py)."""

import unittest

from enigma import Plugboard, Reflector, Rotor, ROTOR_SPECS, REFLECTOR_B, make_machine


def rotor_i(position="A"):
    wiring, notch = ROTOR_SPECS["I"]
    return Rotor("I", wiring, notch, position)


class TestEnigmaStudent(unittest.TestCase):
    def test_invalid_plugboard_pairs(self):
        for bad in (("AB", "BC"), ("AA",), ("A",), ("ABC",), ("AB", "AB")):
            with self.subTest(pairs=bad):
                with self.assertRaises(ValueError):
                    Plugboard(bad)
        too_many = ("AB", "CD", "EF", "GH", "IJ", "KL", "MN", "OP", "QR", "ST", "UV")
        with self.assertRaises(ValueError):
            Plugboard(too_many)

    def test_plugboard_pairs_are_immutable_and_normalized(self):
        board = Plugboard(("dc", "ba"))
        self.assertEqual(board.pairs, ("AB", "CD"))
        self.assertIsInstance(board.pairs, tuple)

    def test_rotor_position_validation(self):
        rotor = rotor_i()
        rotor.position = "q"
        self.assertEqual(rotor.position, "Q")
        for bad in ("1", "AB", "", None, 5):
            with self.subTest(value=bad):
                with self.assertRaises(ValueError):
                    rotor.position = bad
        self.assertEqual(rotor.position, "Q")  # unchanged after bad input

    def test_rotor_advance_wraps_and_notch(self):
        rotor = rotor_i("Z")
        rotor.advance()
        self.assertEqual(rotor.position, "A")
        rotor.position = "Q"
        self.assertTrue(rotor.at_notch)

    def test_forward_backward_inversion_all_positions(self):
        rotor = rotor_i()
        for pos in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            rotor.position = pos
            for x in range(26):
                self.assertEqual(rotor.backward(rotor.forward(x)), x)

    def test_reflector_rejects_bad_wiring(self):
        with self.assertRaises(ValueError):
            Reflector("ABCDEFGHIJKLMNOPQRSTUVWXYZ")  # maps to itself
        with self.assertRaises(ValueError):
            Reflector("A" * 26)  # not a permutation
        Reflector(REFLECTOR_B)  # valid one is accepted

    def test_double_stepping(self):
        machine = make_machine(positions="ADU")
        seen = []
        for _ in range(4):
            machine.encipher_letter("A")
            seen.append(machine.positions)
        self.assertEqual(seen, ["ADV", "AEW", "BFX", "BFY"])

    def test_double_step_at_middle_notch(self):
        machine = make_machine(positions="AEA")  # middle II already at notch E
        machine.encipher_letter("A")
        self.assertEqual(machine.positions, "BFB")

    def test_nonletters_are_discarded_without_stepping(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("1 2 ! ?"), "")
        self.assertEqual(machine.positions, "AAA")
        self.assertEqual(make_machine().process_text("HELLO WORLD!"), "ILBDAAMTAZ")

    def test_reference_vectors(self):
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")

    def test_round_trip_with_plugboard(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        cipher = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(cipher), "ATTACK")

    def test_no_letter_encrypts_to_itself(self):
        machine = make_machine(positions="XYZ", pairs=("AB",))
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 5:
            self.assertNotEqual(machine.encipher_letter(ch), ch)

    def test_set_positions_is_atomic(self):
        machine = make_machine(positions="ADU")
        with self.assertRaises(ValueError):
            machine.set_positions("A?A")
        self.assertEqual(machine.positions, "ADU")

    def test_duplicate_rotor_rejected(self):
        with self.assertRaises(ValueError):
            make_machine(order=("I", "I", "III"))


if __name__ == "__main__":
    unittest.main()
