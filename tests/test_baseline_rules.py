import unittest

from baselines import combined, hypernym_closure


class BaselineRules(unittest.TestCase):
    def test_scoped_phrases(self):
        for stage in combined.STAGES:
            for left, right in [('no dogs', 'dogs'), ('not running', 'running'),
                                ('at most two dogs', 'two dogs')]:
                with self.subTest(stage=stage, left=left):
                    self.assertEqual(combined.predict(left, right, stage=stage), 'NEGATIVE_OTHER')
                    self.assertEqual(combined.predict(right, left, stage=stage), 'NEGATIVE_OTHER')
                    self.assertEqual(combined.predict(left, left, stage=stage), 'EQUIVALENCE')

    def test_true_adjacency(self):
        for stage in ('progressive', 'composed', 'unordered'):
            self.assertEqual(combined.predict('is a building', 'builds', stage=stage), 'NEGATIVE_OTHER')
        spans = combined.lexical_spans(['ice', 'the', 'cream'], compose=True, ignored_words=combined.ARTICLES)
        self.assertNotIn((2, 'ice_cream'), spans[0])
        adjacent = combined.lexical_spans(['ice', 'cream'], compose=True, ignored_words=combined.ARTICLES)
        self.assertIn((2, 'ice_cream'), adjacent[0])
        self.assertEqual(combined.predict('is jumping', 'leaping', stage='composed'), 'EQUIVALENCE')

    def test_unordered_matching_uses_each_source_position_once(self):
        self.assertEqual(combined.predict('tall man and a woman', 'tall man and tall woman', stage='unordered'), 'BACKWARD_ENTAILMENT')

    def test_irregular_plurals_are_directional(self):
        for plural, singular in [('children', 'child'), ('mice', 'mouse')]:
            self.assertEqual(combined.predict(plural, singular, stage='plurals'), 'FORWARD_ENTAILMENT')
            self.assertEqual(combined.predict(singular, plural, stage='plurals'), 'BACKWARD_ENTAILMENT')

    def test_hypernym_covers_all_positions(self):
        self.assertEqual(hypernym_closure.predict('dog', 'red animal'), 'NEGATIVE_OTHER')
        self.assertEqual(hypernym_closure.predict('red dog', 'red animal'), 'FORWARD_ENTAILMENT')
        self.assertEqual(hypernym_closure.predict('dog', 'red animal', legacy=True), 'FORWARD_ENTAILMENT')

    def test_count_bounds_and_noun_matching(self):
        for stage in ('counts', 'composed', 'unordered'):
            for left, right in [
                ('11 Afghan children', 'two children'),
                ('eleven red dogs', 'at least one animal'),
                ('at least forty-five', 'at least 13'),
                ('at most two children', 'at most 11 Afghan children'),
                ('at most two animals', 'at most two dogs'),
            ]:
                with self.subTest(stage=stage, left=left, right=right):
                    self.assertEqual(combined.predict(left, right, stage=stage), 'FORWARD_ENTAILMENT')
                    self.assertEqual(combined.predict(right, left, stage=stage), 'BACKWARD_ENTAILMENT')
            for left, right in [
                ('11 children', 'two Afghan children'),
                ('at most two dogs', 'at most eleven animals'),
                ('exactly two dogs', 'exactly two animals'),
                ('exactly two dogs', 'exactly three dogs'),
                ('two dog owners', 'two dogs'),
                ('at least two', 'at least two dogs'),
                ('at least two dogs', 'exactly two dogs'),
                ('at least two dogs', 'at least two dogs bark'),
                ('two dogs', 'two dogs only'),
            ]:
                with self.subTest(stage=stage, left=left, right=right):
                    self.assertEqual(combined.predict(left, right, stage=stage), 'NEGATIVE_OTHER')
            self.assertEqual(combined.predict('exactly two children', 'exactly 2 children', stage=stage),
                             'EQUIVALENCE')

    def test_counted_modifier_order_depends_on_stage(self):
        left, right = 'three small wet dogs', 'two wet small dogs'
        self.assertEqual(combined.predict(left, right, stage='counts'), 'NEGATIVE_OTHER')
        self.assertEqual(combined.predict(left, right, stage='unordered'), 'FORWARD_ENTAILMENT')

    def test_final_baseline(self):
        for left, right, expected in [
            ('from a bird feeder', 'on a bird feeder', 'NEGATIVE_OTHER'),
            ('in NW Pakistan', 'in Pak', 'NEGATIVE_OTHER'),
            ('small wet dog', 'wet small dog', 'EQUIVALENCE'),
            ('eleven red dogs', 'two red dogs', 'FORWARD_ENTAILMENT'),
            ('ran away', 'run away', 'EQUIVALENCE'),
        ]:
            with self.subTest(left=left):
                self.assertEqual(combined.predict(left, right), expected)
