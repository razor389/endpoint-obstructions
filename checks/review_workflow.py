#!/usr/bin/env python3
"""Behavioral regression tests for frozen evidence and dependency bookkeeping."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import review


class ReviewWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='eo-review-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name, data in {'notes/claim_ledger.json': '{}', 'proof/a.tex': 'A proof',
                           'proof/b.tex': 'B proof', 'conventions.tex': '(-+++)',
                           'question.md': 'Audit the stated claim.'}.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data, encoding='utf-8')
        audit = {'state': 'pending', 'dependencies': [], 'dependency_scope': 'complete',
                 'estimate_role': 'sufficient', 'bootstrap_inputs': [],
                 'hypotheses': [{'statement': 'Regular given phase', 'supplier': 'phase_geometry',
                                 'status': 'assumed'}],
                 'input_files': ['conventions.tex'], 'evidence': []}
        self.ledger = {
            'claims': [{'id': 'A01', 'status': 'conditional', 'claim': 'Claim A', 'file': 'proof/a.tex'},
                       {'id': 'B01', 'status': 'identity', 'claim': 'Claim B', 'file': 'proof/b.tex'}],
            'review_tracking': {'schema_version': 1, 'default_state': 'legacy_untracked',
                               'claims': {'A01': copy.deepcopy(audit), 'B01': copy.deepcopy(audit)}}}
        self.a = self.ledger['review_tracking']['claims']['A01']
        self.b = self.ledger['review_tracking']['claims']['B01']
        self.a['dependencies'] = ['B01']
        self.save()

    def save(self):
        (self.root / 'notes/claim_ledger.json').write_text(json.dumps(self.ledger), encoding='utf-8')

    def seal(self):
        self.save()
        return review.freeze(self.root, 'packet', 'question.md',
                             ['proof/a.tex', 'proof/b.tex', 'conventions.tex'], ['A01'])

    def evidence(self, outcome='review_pass', name='report.md'):
        path = self.root / name
        path.write_text(f'Scoped referee outcome: {outcome}', encoding='utf-8')
        return {'outcome': outcome, 'scope': 'A only; B assumed',
                'report': name, 'report_sha256': review.digest(path.read_bytes()),
                'packet': 'reviews/packet',
                'fingerprint': review.fingerprint(self.root, self.ledger, 'A01')}

    def test_prepare_only_uses_assigned_claims_and_dependencies(self):
        for name in ('agents/01-test.md', 'agents/REVIEW_TEMPLATE.md',
                     '.agents/skills/eo-referee/SKILL.md'):
            p = self.root/name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('Assignment text')
        self.ledger['claims'][0].update(assignment='01', review='Private prior review')
        self.save()
        packet = review.prepare(self.root, '01', 'prepared')
        manifest = json.loads((packet/'manifest.json').read_text())
        self.assertEqual(set(manifest['claims']), {'A01', 'B01'})
        self.assertNotIn('Private prior review', str(manifest))
        self.assertNotIn('notes/claim_ledger.json', manifest['inputs'])
        self.assertEqual(review.packet_errors(self.root, 'reviews/prepared'), [])

    def test_record_negative_then_scoped_correction(self):
        packet = self.seal()
        (packet/'report.md').write_text('Test objection')
        review.record(self.root, 'packet', ['A01'], 'changes_requested', 'Step one', [])
        second = review.freeze(self.root, 'second', 'question.md',
            ['proof/a.tex', 'proof/b.tex', 'conventions.tex'], ['A01'])
        (second/'report.md').write_text('Test verification')
        review.record(self.root, 'second', ['A01'], 'correction_verified', 'Step one',
                      ['reviews/packet/report.md'])
        ledger = review.load_ledger(self.root)
        audits = review.records(ledger)[1]
        self.assertEqual(audits['B01']['state'], 'pending')
        self.assertEqual(len(audits['A01']['evidence']), 2)
        self.assertEqual(review.validate(self.root, ledger), ([], []))

    def test_record_rejects_stale_input_and_preserves_ledger(self):
        packet = self.seal()
        (packet/'report.md').write_text('Test report')
        (self.root/'proof/b.tex').write_text('Changed proof')
        with self.assertRaisesRegex(ValueError, 'stale'):
            review.record(self.root, 'packet', ['A01'], 'review_pass', 'Step one', [])
        self.assertEqual(review.load_ledger(self.root), self.ledger)

    def test_record_refuses_repeat_and_tampered_report(self):
        packet = self.seal()
        (packet/'report.md').write_text('Test positive')
        review.record(self.root, 'packet', ['A01'], 'review_pass', 'Step one', [])
        with self.assertRaisesRegex(ValueError, 'already recorded'):
            review.record(self.root, 'packet', ['A01'], 'review_pass', 'Step one', [])
        (packet/'report.md').write_text('Test alteration')
        errors, _ = review.validate(self.root, review.load_ledger(self.root))
        self.assertTrue(any('report hash changed' in e for e in errors))

    def test_freeze_copies_actual_uncommitted_bytes_and_dependencies(self):
        packet = self.seal()
        manifest = json.loads((packet / 'manifest.json').read_text())
        self.assertEqual(set(manifest['claims']), {'A01', 'B01'})
        self.assertEqual((packet / 'inputs/proof/a.tex').read_text(), 'A proof')
        self.assertEqual(review.packet_errors(self.root, 'reviews/packet'), [])

    def test_frozen_packet_is_never_overwritten(self):
        self.seal()
        with self.assertRaisesRegex(ValueError, 'overwrite'):
            self.seal()

    def test_missing_transitive_input_rejected_before_write(self):
        with self.assertRaisesRegex(ValueError, 'lacks'):
            review.freeze(self.root, 'packet', 'question.md', ['proof/a.tex'], ['A01'])
        self.assertFalse((self.root / 'reviews/packet').exists())

    def test_cycle_and_unknown_dependency_rejected(self):
        self.b['dependencies'] = ['A01']
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('cycle' in e for e in errors))
        self.b['dependencies'] = ['UNKNOWN']
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('Unknown proof dependency' in e for e in errors))

    def test_positive_maturity_requires_evidence(self):
        self.a['state'] = 'review_pass'
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('lacks current' in e for e in errors))

    def test_correction_state_cannot_be_inferred_from_ordinary_pass(self):
        self.seal()
        self.a['evidence'].append(self.evidence())
        self.a['state'] = 'correction_verified'
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('lacks current' in e for e in errors))

    def test_current_scoped_pass_does_not_accept_dependency(self):
        self.seal()
        self.a['evidence'].append(self.evidence())
        self.a['state'] = 'review_pass'
        self.assertEqual(review.validate(self.root, self.ledger), ([], []))
        self.assertEqual(self.b['state'], 'pending')

    def test_transitive_change_invalidates_pass(self):
        self.seal()
        self.a['evidence'].append(self.evidence())
        self.a['state'] = 'review_pass'
        (self.root / 'proof/b.tex').write_text('Changed dependency')
        errors, warnings = review.validate(self.root, self.ledger)
        self.assertTrue(any('lacks current' in e for e in errors))
        self.assertTrue(any('stale' in w for w in warnings))
        self.assertEqual(review.packet_errors(self.root, 'reviews/packet'), [])

    def test_claim_and_hypothesis_changes_invalidate_fingerprint(self):
        original = review.fingerprint(self.root, self.ledger, 'A01')
        self.a['hypotheses'][0]['status'] = 'proved_in_candidate'
        self.assertNotEqual(original, review.fingerprint(self.root, self.ledger, 'A01'))
        changed = review.fingerprint(self.root, self.ledger, 'A01')
        self.ledger['claims'][0]['claim'] = 'Stronger claim'
        self.assertNotEqual(changed, review.fingerprint(self.root, self.ledger, 'A01'))

    def test_review_prose_and_maturity_do_not_change_fingerprint(self):
        original = review.fingerprint(self.root, self.ledger, 'A01')
        self.ledger['claims'][0]['review'] = 'New bookkeeping'
        self.a['state'] = 'changes_requested'
        self.assertEqual(original, review.fingerprint(self.root, self.ledger, 'A01'))

    def test_report_and_frozen_input_tampering_detected(self):
        self.seal()
        self.a['evidence'].append(self.evidence())
        (self.root / 'report.md').write_text('Changed report')
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('report hash changed' in e for e in errors))
        (self.root / 'reviews/packet/inputs/proof/a.tex').write_text('Changed frozen proof')
        self.assertTrue(review.packet_errors(self.root, 'reviews/packet'))

    def test_frozen_contract_tampering_detected(self):
        packet = self.seal()
        path = packet / 'manifest.json'
        manifest = json.loads(path.read_text())
        manifest['claims']['A01']['claim']['claim'] = 'Changed frozen statement'
        path.write_text(json.dumps(manifest))
        self.assertTrue(any('contract' in e for e in review.packet_errors(self.root, 'reviews/packet')))

    def test_negative_review_cannot_be_hidden_behind_earlier_pass(self):
        self.seal()
        self.a['evidence'] = [self.evidence(), self.evidence('changes_requested', 'objection.md')]
        self.a['state'] = 'review_pass'
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('lacks current' in e for e in errors))

    def test_correction_must_preserve_original_report(self):
        self.seal()
        correction = self.evidence('correction_verified', 'correction.md')
        self.a['evidence'] = [correction]
        self.a['state'] = 'correction_verified'
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('earlier reports' in e for e in errors))
        original = self.evidence('changes_requested', 'original.md')
        correction['corrects'] = ['original.md']
        self.a['evidence'] = [original, correction]
        self.assertEqual(review.validate(self.root, self.ledger), ([], []))

    def test_unknown_dependencies_not_invented_and_bootstrap_not_a_dag_edge(self):
        self.a['dependencies'] = None
        self.a['dependency_scope'] = 'unmapped'
        self.a['bootstrap_inputs'] = ['A01 improves itself if the gain is small']
        errors, warnings = review.validate(self.root, self.ledger)
        self.assertEqual(errors, [])
        self.assertTrue(any('unmapped' in w for w in warnings))

    def test_path_escape_rejected(self):
        for path in ('../outside', '/outside', 'C:/outside', 'proof/../../outside', 'proof\\a.tex'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                review.local(self.root, path)

    def test_blind_packet_omits_claim_answers(self):
        packet = review.freeze(self.root, 'blind', 'question.md', ['conventions.tex'], [], 'blind-derivation')
        self.assertEqual(json.loads((packet / 'manifest.json').read_text())['claims'], {})
        with self.assertRaisesRegex(ValueError, 'Blind packets'):
            review.freeze(self.root, 'bad-blind', 'question.md',
                          ['proof/a.tex', 'proof/b.tex', 'conventions.tex'], ['A01'], 'blind-derivation')

    def test_preservation_detects_changes_and_deletion(self):
        manifest = {'files': {'proof/a.tex': review.digest((self.root / 'proof/a.tex').read_bytes())}}
        (self.root / 'preserved.json').write_text(json.dumps(manifest))
        self.assertEqual(review.preservation_errors(self.root, 'preserved.json'), [])
        (self.root / 'proof/a.tex').write_text('changed')
        self.assertTrue(review.preservation_errors(self.root, 'preserved.json'))
        (self.root / 'proof/a.tex').unlink()
        self.assertTrue(review.preservation_errors(self.root, 'preserved.json'))

    def test_referenced_skill_template_is_required_before_freezing(self):
        skill = self.root / '.agents/skills/example/SKILL.md'
        skill.parent.mkdir(parents=True)
        skill.write_text('Use `templates/estimate-card.md` for this audit.')
        with self.assertRaisesRegex(ValueError, 'skill support'):
            review.freeze(self.root, 'incomplete', 'question.md',
                          ['.agents/skills/example/SKILL.md'], [])
        self.assertFalse((self.root / 'reviews/incomplete').exists())
        template = self.root / 'templates/estimate-card.md'
        template.parent.mkdir()
        template.write_text('State the hypothesis suppliers and raw sum.')
        packet = review.freeze(self.root, 'complete', 'question.md',
                               ['.agents/skills/example/SKILL.md', 'templates/estimate-card.md'], [])
        self.assertEqual((packet / 'inputs/templates/estimate-card.md').read_bytes(), template.read_bytes())

    def test_active_preservation_can_be_retired_without_resetting_snapshot(self):
        path = self.root / 'preserved.json'
        path.write_text(json.dumps({'files': {'proof/a.tex': review.digest((self.root / 'proof/a.tex').read_bytes())}}))
        original = path.read_bytes()
        entry = {'manifest': 'preserved.json', 'status': 'active', 'scope_task': 'test'}
        self.ledger['review_tracking']['preservation'] = entry
        (self.root / 'proof/a.tex').write_text('An authorized later correction')
        errors, _ = review.validate(self.root, self.ledger)
        self.assertTrue(any('protected artifact' in e for e in errors))
        entry['status'] = 'historical'
        self.assertEqual(review.validate(self.root, self.ledger), ([], []))
        self.assertEqual(path.read_bytes(), original)


if __name__ == '__main__':
    unittest.main()
