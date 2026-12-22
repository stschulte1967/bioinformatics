import unittest

from lib.dp import (
    hamming_distance,
    lcs_back_track,
    neighbors,
    nodes_without_incoming_edges,
    output_lcs,
    longest_path_in_dag
)


class LcsBackTrackTests(unittest.TestCase):
    def test_empty_string_has_empty_backtrack(self):
        backtrack = lcs_back_track("", "AC")

        self.assertEqual(len(backtrack), 1)
        self.assertEqual(backtrack[0], ["", "", ""])

    def test_backtrack_shape_and_match_marker(self):
        backtrack = lcs_back_track("AC", "AG")

        self.assertEqual(len(backtrack), 3)
        self.assertTrue(all(len(row) == 3 for row in backtrack))
        self.assertEqual(backtrack[1][1], "\\")

    def test_output_lcs_for_empty_prefix(self):
        backtrack = lcs_back_track("AC", "AG")

        self.assertEqual(output_lcs(backtrack, "AC", 0, 2), "")
        self.assertEqual(output_lcs(backtrack, "AC", 2, 0), "")

    def test_output_lcs_for_repeated_characters(self):
        backtrack = lcs_back_track("ATA", "AAT")

        self.assertEqual(output_lcs(backtrack, "ATA", 3, 3), "AT")

    def test_output_lcs_for_no_common_character(self):
        backtrack = lcs_back_track("ABC", "XYZ")

        self.assertEqual(output_lcs(backtrack, "ABC", 3, 3), "")


class HammingDistanceTests(unittest.TestCase):
    def test_identical_strings(self):
        self.assertEqual(hamming_distance("ACGT", "ACGT"), 0)

    def test_all_characters_differ(self):
        self.assertEqual(hamming_distance("AAAA", "TTTT"), 4)

    def test_empty_strings(self):
        self.assertEqual(hamming_distance("", ""), 0)


class NeighborsTests(unittest.TestCase):
    def test_d_zero_returns_pattern(self):
        self.assertEqual(neighbors("AC", 0), ["AC"])

    def test_single_character_with_distance_one(self):
        self.assertCountEqual(neighbors("A", 1), ["A", "C", "G", "T"])

    def test_distance_one_neighborhood(self):
        actual = set(neighbors("AA", 1))
        expected = {"AA", "CA", "GA", "TA", "AC", "AG", "AT"}

        self.assertEqual(actual, expected)
        for neighbor in actual:
            self.assertLessEqual(hamming_distance("AA", neighbor), 1)


class NodesWithoutIncomingEdgesTests(unittest.TestCase):
    def test_source_node(self):
        graph = {0: [1], 1: []}

        self.assertEqual(nodes_without_incoming_edges(graph), [0])

    def test_isolated_node_is_a_source(self):
        graph = {0: [1], 1: [], 2: []}

        self.assertCountEqual(nodes_without_incoming_edges(graph), [0, 2])

    def test_disconnected_nodes(self):
        graph = {0: [1, 2], 1: [3], 2: [], 3: []}

        self.assertEqual(nodes_without_incoming_edges(graph), [0])

    def test_for_example1_graph(self):
            graph = {0: [1], 1: [2], 3: [1], 4: [2]}
    
            self.assertEqual(nodes_without_incoming_edges(graph), [0, 3, 4])

class ComparingQuiz1(unittest.TestCase):
    def test_longest_common_sequence(self):
        s: str = "TGTACG"
        t: str = "GCTAGT"

        self.assertEqual(output_lcs(lcs_back_track(s, t), s, len(s), len(t)), "GTAG")

    def test_dag(self):
        e: dict[int, list[tuple[int, int]]] = {}
       
        e = {0:[(1,3),(2,6),(3,5)],1:[(2,2),(5,4)], 
             2:[(4,4),(5,3),(6,7)],3:[(4,4),(5,5)],
             4:[(6,2)],5:[(6,1)] }

        self.assertCountEqual(longest_path_in_dag(0,6,e), (13,[1, 2, 3]))

    #def test_disconnected_nodes(self):
    #    graph = {0: [1, 2], 1: [3], 2: [], 3: []}

    #    self.assertEqual(nodes_without_incoming_edges(graph), [0])

    #def test_for_example1_graph(self):
    #        graph = {0: [1], 1: [2], 3: [1], 4: [2]}
    # 
    #        self.assertEqual(nodes_without_incoming_edges(graph), [0, 3, 4])


if __name__ == "__main__":
    unittest.main()
