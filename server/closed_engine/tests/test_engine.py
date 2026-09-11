import unittest, tempfile, json
from pathlib import Path
from pfi_engine import PFIEngine, AssessmentError, RegistryError
ROOT=Path(__file__).resolve().parents[1]
E=PFIEngine(ROOT/'pfi_registry_v1.1.1.json')

def all_levels(n=5): return {cid:n for cid in E.constructs}

class TestRegistry(unittest.TestCase):
 def test_registry_integrity(self): self.assertTrue(E.validate_registry())
 def test_counts(self):
  self.assertEqual((len(E.dimensions),len(E.constructs),len(E.relationships),len(E.topics),len(E.mds)),(8,43,23,24,62))
  self.assertEqual(len(E.r['etr_direct'])+len(E.r['etr_relational'])+len(E.r['es4_configurations']),101)
 def test_anchors(self): self.assertEqual(sum(len(c['response_anchors']) for c in E.r['constructs']),258)

class TestMath(unittest.TestCase):
 def fixture(self,zeros):
  d={x:100 for x in E.weights}; d.update({z:0 for z in zeros}); return E.score_from_dimensions(d)
 def test_M01(self): self.assertEqual((self.fixture(['CG','BSLE'])['composite_full_precision'],self.fixture(['CG','BSLE'])['published_result']), (90.5887,91))
 def test_M02(self): self.assertEqual((self.fixture(['CG','MCE'])['composite_full_precision'],self.fixture(['CG','MCE'])['published_result']), (90.5887,91))
 def test_M03(self): self.assertEqual((self.fixture(['BSLE','MCE'])['composite_full_precision'],self.fixture(['BSLE','MCE'])['published_result']), (88.433,88))
 def test_M04(self): self.assertEqual((self.fixture(['PEAR'])['composite_full_precision'],self.fixture(['PEAR'])['published_result']), (79.2973,79))
 def test_midpoint_exceedance(self):
  self.assertEqual(E.publish_midpoint_exceedance(__import__('decimal').Decimal('74.5')),74)
  self.assertEqual(E.publish_midpoint_exceedance(__import__('decimal').Decimal('74.500001')),75)

class TestRouting(unittest.TestCase):
 def test_F01_dual_provenance_dedup(self):
  r=all_levels(5); r['CP1']=0; o=E.assess(r)
  c=[x for x in o['examination_agenda'] if x['md_id']=='MD43-001'][0]
  self.assertEqual({p['source_family'] for p in c['provenance']},{'ES-1S','ES-1U'})
  self.assertEqual(sum(x['md_id']=='MD43-001' for x in o['examination_agenda']),1)
 def test_F02_ulv_only(self):
  r=all_levels(5); r['CP1']=1; o=E.assess(r)
  c=[x for x in o['examination_agenda'] if x['md_id']=='MD43-001'][0]
  self.assertEqual([p['source_family'] for p in c['provenance']],['ES-1U'])
 def test_F03_no_direct_at_L2(self):
  r=all_levels(5); r['CP1']=2; o=E.assess(r)
  self.assertFalse(any(x['md_id']=='MD43-001' for x in o['examination_agenda']))
 def test_F04_disconnect_fanout(self):
  o=E.assess(all_levels(5),{'CRR43-06':'Disconnect'})
  self.assertEqual({x['md_id'] for x in o['examination_agenda']},{'MD43-014','MD43-015','MD43-016'})
 def test_F05_alignment_no_route(self): self.assertEqual(E.assess(all_levels(5),{'CRR43-06':'Alignment'})['examination_agenda'],[])
 def test_F06_fanout(self):
  o=E.assess(all_levels(5),{'CRR43-11':'Disconnect'})
  self.assertEqual({x['md_id'] for x in o['examination_agenda']},{'MD43-031','MD43-042','MD43-043'})
 def test_F07_exact_convergence(self):
  r=all_levels(5); r['RM2']=0; o=E.assess(r,{'CRR43-08':'Disconnect'})
  c=[x for x in o['examination_agenda'] if x['md_id']=='MD43-019'][0]
  self.assertEqual({p['source_family'] for p in c['provenance']},{'ES-1S','ES-1U','ES-2'})
  self.assertTrue(any(x['md_id']=='MD43-020' for x in o['examination_agenda']))
 def test_F08_no_inferred_relationship(self):
  r=all_levels(5); r['PE4']=0; r['PE7']=0; o=E.assess(r)
  self.assertTrue({'MD43-034','MD43-035'}.issubset({x['md_id'] for x in o['examination_agenda']}))
  self.assertFalse(any(x['md_id']=='MD43-036' for x in o['examination_agenda']))
 def test_F09_E407(self):
  r=all_levels(5); r.update({'PE4':2,'PE7':2,'GM2':2}); o=E.assess(r)
  self.assertIn('E4-07',o['active_es4']); self.assertEqual([x['md_id'] for x in o['examination_agenda']],['MD43-036'])
 def test_F10_structural_na_no_route(self):
  r=all_levels(5); r['BL1']={'state':'structural_na'}; o=E.assess(r)
  self.assertFalse(any(x['md_id']=='MD43-037' for x in o['examination_agenda']))
 def test_F11_ic_neutral_and_numeric(self):
  r=all_levels(5); r['NS3']={'state':'numeric','level':5,'path':'intentional_choice'}
  o=E.assess(r)
  self.assertEqual(o['dimension_results']['PFSR'],100.0)
  self.assertFalse(any(s['construct_id']=='NS3' for s in o['signals']))
  q=next(x for x in o['qes'] if x['construct_id']=='NS3'); self.assertEqual(q['path'],'intentional_choice')
 def test_ic_cannot_recode_low_score(self):
  r=all_levels(5); r['NS3']={'state':'numeric','level':1,'path':'intentional_choice'}
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_F12_E404(self):
  r=all_levels(5); [r.__setitem__(f'RM{i}',2) for i in range(1,7)]; o=E.assess(r)
  self.assertIn('E4-04',o['active_es4']); self.assertTrue(any(x['md_id']=='MD43-018' for x in o['examination_agenda']))
 def test_F13_no_runtime_set_construction(self):
  r=all_levels(5); r.update({'CP3':2,'GM1':2,'PE1':2,'CG2':2}); self.assertEqual(E.assess(r)['active_es4'],[])
 def test_F14_same_construct_not_merge(self):
  o=E.assess(all_levels(5),{'CRR43-03':'Disconnect','CRR43-23':'Disconnect'})
  keys={(x['topic_id'],x['md_id']) for x in o['examination_agenda']}; self.assertEqual(len(keys),len(o['examination_agenda']))
 def test_F16_IR0_semantic_disconnect_still_routes(self): self.assertTrue(E.assess(all_levels(5),{'CRR43-01':'Disconnect'})['examination_agenda'])
 def test_F17_no_ranking_field(self):
  r=all_levels(0); o=E.assess(r,{'CRR43-06':'Disconnect'}); self.assertTrue(o['examination_agenda']); self.assertFalse(any('priority' in x or 'severity' in x or 'rank' in x for x in o['examination_agenda']))
 def test_F18_unknown_semantics_fail_closed(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-01':'maybe'})

if __name__=='__main__': unittest.main()

class TestQERStateMachine(unittest.TestCase):
 def test_F15_mixed_routes_disconnect_only(self):
  o=E.assess(all_levels(5),{'CRR43-06':{'state':'Mixed','constituents':[{'state':'Disconnect'},{'state':'Alignment'}]}})
  self.assertEqual({x['md_id'] for x in o['examination_agenda']},{'MD43-014','MD43-015','MD43-016'})
  q=o['qer_evaluations']; self.assertEqual([x['relationship_state'] for x in q],['Disconnect','Alignment'])
  self.assertTrue(q[0]['routeable_disconnect']); self.assertFalse(q[1]['routeable_disconnect'])
 def test_mixed_requires_both_constituent_types(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-06':{'state':'Mixed','constituents':['Disconnect','Disconnect']}})
 def test_structural_na_terminates_dependent_qer(self):
  r=all_levels(5); r['BL1']={'state':'structural_na'}; r['BL2']={'state':'structural_na'}
  o=E.assess(r,{'CRR43-12':'Disconnect'})
  self.assertFalse(any(x['md_id'] in {'MD43-037','MD43-038','MD43-039'} for x in o['examination_agenda']))
  q=o['qer_evaluations'][0]; self.assertEqual(q['relationship_state'],'Terminated'); self.assertEqual(q['reason'],'structural_na')

class TestSyntheticPortfolioSuite(unittest.TestCase):
 def test_S01_strategic_masking(self):
  r=all_levels(5)
  for cid,c in E.constructs.items():
   if c['dimension_code'] in ('CG','BSLE'): r[cid]=0
  o=E.assess(r)
  self.assertEqual((o['published_result'],o['classification']),(91,'Strategic'))
  self.assertEqual(o['dimension_results']['CG'],0.0); self.assertEqual(o['dimension_results']['BSLE'],0.0)
  self.assertTrue(any(s['construct_id'].startswith('CG') for s in o['signals']))
  self.assertTrue(any(s['construct_id'].startswith('BL') for s in o['signals']))
 def test_S02_all_L2_revenue(self):
  r=all_levels(5)
  for cid in [f'RM{i}' for i in range(1,7)]: r[cid]=2
  o=E.assess(r)
  self.assertEqual(o['active_es4'],['E4-04','E4-05'])
  self.assertEqual([(x['topic_id'],x['md_id']) for x in o['examination_agenda']],[('ET43-07','MD43-018'),('ET43-08','MD43-020')])
 def test_S03_emerging_model_ic(self):
  r=all_levels(5); r['NS3']={'state':'numeric','level':5,'path':'intentional_choice'}
  o=E.assess(r)
  self.assertFalse(any(s['construct_id']=='NS3' for s in o['signals']))
  self.assertEqual(o['examination_agenda'],[])
 def test_S04_structural_na_balances(self):
  r=all_levels(5); r['BL1']={'state':'structural_na'}; r['BL2']={'state':'structural_na'}
  o=E.assess(r,{'CRR43-12':'Disconnect'})
  self.assertFalse(any(x['md_id'] in {'MD43-037','MD43-038','MD43-039'} for x in o['examination_agenda']))
 def test_S05_adoption_mixed_state(self):
  r=all_levels(5); r['CP5']=0; r['CG6']=0
  o=E.assess(r,{'CRR43-02':'Disconnect','CRR43-19':'Alignment'})
  ids={x['md_id'] for x in o['examination_agenda']}
  self.assertTrue({'MD43-057','MD43-058','MD43-007'} <= ids)
  self.assertFalse({'MD43-008','MD43-030'} & ids)
 def test_S06_governance_collision(self):
  r=all_levels(5); r['GM2']=0; r['GM3']=0
  o=E.assess(r,{'CRR43-05':'Disconnect','CRR43-18':'Disconnect'})
  ids={x['md_id'] for x in o['examination_agenda']}
  self.assertTrue({'MD43-012','MD43-061','MD43-013','MD43-034','MD43-035','MD43-036'} <= ids)
  c=next(x for x in o['examination_agenda'] if x['md_id']=='MD43-012')
  self.assertEqual({p['source_family'] for p in c['provenance']},{'ES-1S','ES-1U','ES-2'})
 def test_S07_pricing_margin_chain(self):
  r=all_levels(5)
  for cid in ('RM2','RM5','MC1','MC5'): r[cid]=0
  o=E.assess(r,{'CRR43-08':'Disconnect','CRR43-10':'Disconnect','CRR43-14':'Alignment'})
  ids={x['md_id'] for x in o['examination_agenda']}
  self.assertTrue({'MD43-019','MD43-020','MD43-059','MD43-045','MD43-023'} <= ids)
  c=next(x for x in o['examination_agenda'] if x['md_id']=='MD43-019')
  self.assertEqual({p['source_family'] for p in c['provenance']},{'ES-1S','ES-1U','ES-2'})
 def test_S08_routing_resource_cost(self):
  r=all_levels(5); r.update({'PE6':2,'BL3':2,'MC2':2})
  o=E.assess(r); self.assertEqual(o['active_es4'],['E4-08']); self.assertEqual([x['md_id'] for x in o['examination_agenda']],['MD43-043'])
 def test_S09_growth_multi_route(self):
  r=all_levels(5); r.update({'CG1':2,'CG3':2,'CG5':2})
  o=E.assess(r); self.assertEqual(o['active_es4'],['E4-10']); self.assertEqual([x['md_id'] for x in o['examination_agenda']],['MD43-052'])
 def test_S10_alignment_only(self):
  o=E.assess(all_levels(5),{'CRR43-01':'Alignment','CRR43-05':'Alignment','CRR43-21':'Alignment'})
  self.assertEqual(o['examination_agenda'],[])
 def test_S11_ir_m_split(self):
  o=E.assess(all_levels(5),{'CRR43-06':['Disconnect','Alignment']})
  self.assertEqual({x['md_id'] for x in o['examination_agenda']},{'MD43-014','MD43-015','MD43-016'})
 def test_S12_dense_portfolio_no_priority_semantics(self):
  r=all_levels(0)
  rel={'CRR43-02':'Disconnect','CRR43-05':'Disconnect','CRR43-08':'Disconnect','CRR43-11':'Disconnect','CRR43-21':'Disconnect'}
  o=E.assess(r,rel)
  self.assertGreater(len(o['examination_agenda']),20)
  for x in o['examination_agenda']:
   self.assertFalse(set(x) & {'priority','severity','rank','confidence'})
  keys=[(x['topic_id'],x['md_id']) for x in o['examination_agenda']]; self.assertEqual(len(keys),len(set(keys)))

class TestOutputContract(unittest.TestCase):
 def test_output_schema(self):
  import jsonschema
  schema=json.loads((ROOT/'pfi_output_schema_v0.4.0.json').read_text())
  jsonschema.validate(E.assess(all_levels(5)),schema)
 def test_deterministic_output(self):
  r=all_levels(5); r['CP1']=0
  a=E.assess(r,{'CRR43-01':'Disconnect'}); b=E.assess(r,{'CRR43-01':'Disconnect'})
  self.assertEqual(a,b)



class TestCanonicalDeterminism(unittest.TestCase):
 def test_response_input_order_does_not_change_output(self):
  a=all_levels(5); a['CP1']=0; a['RM2']=1
  b=dict(reversed(list(a.items())))
  self.assertEqual(E.assess(a),E.assess(b))
 def test_relationship_input_order_does_not_change_output(self):
  rel_a={'CRR43-21':'Disconnect','CRR43-05':'Alignment','CRR43-02':'Disconnect'}
  rel_b={'CRR43-02':'Disconnect','CRR43-05':'Alignment','CRR43-21':'Disconnect'}
  self.assertEqual(E.assess(all_levels(5),rel_a),E.assess(all_levels(5),rel_b))
 def test_boolean_response_rejected(self):
  r=all_levels(5); r['CP1']=True
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_relationship_states_must_be_mapping(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),['CRR43-01'])
 def test_all_l2_revenue_both_predicates_are_independent(self):
  r=all_levels(5)
  for cid in [f'RM{i}' for i in range(1,7)]: r[cid]=2
  o=E.assess(r)
  self.assertEqual(o['active_es4'],['E4-04','E4-05'])
  self.assertEqual({x['md_id'] for x in o['examination_agenda']},{'MD43-018','MD43-020'})

class TestStableRequestContract(unittest.TestCase):
 def test_request_schema_accepts_canonical_request(self):
  import jsonschema
  schema=json.loads((ROOT/'pfi_assessment_request_schema_v0.4.0.json').read_text())
  jsonschema.validate({'responses':all_levels(5)},schema)
 def test_request_schema_rejects_missing_construct(self):
  import jsonschema
  schema=json.loads((ROOT/'pfi_assessment_request_schema_v0.4.0.json').read_text())
  r=all_levels(5); r.pop('CP1')
  with self.assertRaises(jsonschema.ValidationError): jsonschema.validate({'responses':r},schema)
 def test_evaluate_request_equals_direct_assess(self):
  req={'responses':all_levels(5),'relationship_states':{'CRR43-01':'Disconnect'}}
  self.assertEqual(E.evaluate_request(req),E.assess(req['responses'],req['relationship_states']))
 def test_evaluate_request_rejects_presentation_fields(self):
  with self.assertRaises(AssessmentError): E.evaluate_request({'responses':all_levels(5),'priority':'high'})

class TestGoldenAssessments(unittest.TestCase):
 def test_golden_fixture_suite(self):
  data=json.loads((ROOT/'golden_assessments_v0.4.0.json').read_text())
  self.assertEqual(data['version'],'0.4.0')
  for f in data['fixtures']:
   with self.subTest(fixture=f['id']):
    o=E.evaluate_request(f['request']); exp=f['expect']
    if 'published_result' in exp: self.assertEqual(o['published_result'],exp['published_result'])
    if 'classification' in exp: self.assertEqual(o['classification'],exp['classification'])
    if 'active_es4' in exp: self.assertEqual(o['active_es4'],exp['active_es4'])
    if 'agenda_md_ids' in exp: self.assertEqual([x['md_id'] for x in o['examination_agenda']],exp['agenda_md_ids'])
    if 'signal_construct_absent' in exp: self.assertFalse(any(x['construct_id']==exp['signal_construct_absent'] for x in o['signals']))
    if 'qer_state' in exp: self.assertTrue(o['qer_evaluations']); self.assertEqual(o['qer_evaluations'][0]['relationship_state'],exp['qer_state'])
    if 'agenda_min_count' in exp: self.assertGreaterEqual(len(o['examination_agenda']),exp['agenda_min_count'])
    for field in exp.get('forbidden_agenda_fields',[]): self.assertFalse(any(field in x for x in o['examination_agenda']))


class TestAdversarialHardening(unittest.TestCase):
 def test_responses_must_be_mapping(self):
  with self.assertRaises(AssessmentError): E.assess([5]*43)
 def test_response_object_requires_explicit_state(self):
  r=all_levels(5); r['CP1']={'level':5}
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_response_object_rejects_unknown_field(self):
  r=all_levels(5); r['CP1']={'state':'numeric','level':5,'note':'x'}
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_dict_boolean_level_rejected(self):
  r=all_levels(5); r['CP1']={'state':'numeric','level':True}
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_path_metadata_only_on_ic_eligible_constructs(self):
  r=all_levels(5); r['CP1']={'state':'numeric','level':5,'path':'capability'}
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_structural_na_rejects_path(self):
  r=all_levels(5); r['BL1']={'state':'structural_na','path':'capability'}
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_e401_blocked_by_ns1_intentional_choice(self):
  r=all_levels(5); r['CP1']=2; r['CP2']=2; r['NS1']={'state':'numeric','level':2,'path':'intentional_choice'}
  # IC is not authorized below L3, so the malformed attempt fails before ES-4 evaluation.
  with self.assertRaises(AssessmentError): E.assess(r)
 def test_e406_does_not_fire_when_ns2_intentional_choice(self):
  # Governing IC path can only exist at L3+, so it cannot satisfy the exact L2 predicate.
  r=all_levels(5); r['NS2']={'state':'numeric','level':3,'path':'intentional_choice'}; r['GM4']=2
  self.assertNotIn('E4-06',E.assess(r)['active_es4'])
 def test_split_relationship_requires_two_constituents(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-06':['Disconnect']})
 def test_relationship_constituent_rejects_unknown_field(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-06':{'state':'Mixed','constituents':[{'state':'Disconnect','why':'x'},{'state':'Alignment'}]}})
 def test_nonmixed_relationship_rejects_constituents_field(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-06':{'state':'Disconnect','constituents':['Alignment']}})
 def test_mixed_rejects_unknown_parent_field(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-06':{'state':'Mixed','constituents':['Disconnect','Alignment'],'priority':'high'}})
 def test_empty_relationship_list_rejected(self):
  with self.assertRaises(AssessmentError): E.assess(all_levels(5),{'CRR43-06':[]})
 def test_registry_rejects_unknown_relationship_construct(self):
  import copy
  r=copy.deepcopy(E.r); r['relationships'][0]['constructs'][0]='BAD'
  with tempfile.TemporaryDirectory() as d:
   q=Path(d)/'r.json'; q.write_text(json.dumps(r))
   with self.assertRaises(RegistryError): PFIEngine(q)
 def test_registry_rejects_duplicate_direct_construct_binding(self):
  import copy
  r=copy.deepcopy(E.r); r['etr_direct'][1]['construct_id']=r['etr_direct'][0]['construct_id']
  with tempfile.TemporaryDirectory() as d:
   q=Path(d)/'r.json'; q.write_text(json.dumps(r))
   with self.assertRaises(RegistryError): PFIEngine(q)
 def test_registry_rejects_noncontiguous_classification_bands(self):
  import copy
  r=copy.deepcopy(E.r); r['classifications'][1]['min_published']=31
  with tempfile.TemporaryDirectory() as d:
   q=Path(d)/'r.json'; q.write_text(json.dumps(r))
   with self.assertRaises(RegistryError): PFIEngine(q)
 def test_registry_rejects_duplicate_weight_dimension(self):
  import copy
  r=copy.deepcopy(E.r); r['weights'][1]['dimension']=r['weights'][0]['dimension']
  with tempfile.TemporaryDirectory() as d:
   q=Path(d)/'r.json'; q.write_text(json.dumps(r))
   with self.assertRaises(RegistryError): PFIEngine(q)


class TestPropertyAndConformance(unittest.TestCase):
 def test_crr43_17_never_collapses_into_omnibus_candidate(self):
  o=E.assess(all_levels(5),{'CRR43-17':'Disconnect'})
  ids=[x['md_id'] for x in o['examination_agenda']]
  self.assertEqual(ids,['MD43-027','MD43-028'])
  self.assertEqual(len(o['examination_agenda']),2)
 def test_score_helper_rejects_out_of_range_and_nonfinite(self):
  d={k:100 for k in E.weights}
  for bad in (-1,101,float('nan'),float('inf'),True):
   x=dict(d); x['CPV']=bad
   with self.subTest(bad=repr(bad)):
    with self.assertRaises(AssessmentError): E.score_from_dimensions(x)
 def test_randomized_valid_assessments_stay_bounded_and_schema_valid(self):
  import random, jsonschema
  rng=random.Random(43101)
  schema=json.loads((ROOT/'pfi_output_schema_v0.4.0.json').read_text())
  rel_ids=list(E.relationships)
  for i in range(200):
   r={cid:rng.randint(0,5) for cid in E.constructs}
   # Exercise governed alternative states without inventing new score values.
   if rng.random()<0.25: r['BL1']={'state':'structural_na'}
   if rng.random()<0.25: r['BL2']={'state':'structural_na'}
   for cid in ('NS1','NS2','NS3'):
    if rng.random()<0.20:
     r[cid]={'state':'numeric','level':rng.randint(3,5),'path':'intentional_choice'}
   rel={}
   for rid in rng.sample(rel_ids,rng.randint(0,6)):
    state=rng.choice(['Disconnect','Alignment','none','Mixed'])
    rel[rid]={'state':'Mixed','constituents':['Disconnect','Alignment']} if state=='Mixed' else state
   o=E.assess(r,rel)
   self.assertTrue(0 <= o['published_result'] <= 100)
   self.assertTrue(all(0 <= v <= 100 for v in o['dimension_results'].values()))
   self.assertEqual(len({(x['topic_id'],x['md_id']) for x in o['examination_agenda']}),len(o['examination_agenda']))
   self.assertFalse(any(set(x) & {'priority','severity','rank','confidence'} for x in o['examination_agenda']))
   jsonschema.validate(o,schema)
 def test_randomized_input_order_equivalence(self):
  import random
  rng=random.Random(43002)
  for _ in range(50):
   items=[(cid,rng.randint(0,5)) for cid in E.constructs]
   r1=dict(items); rng.shuffle(items); r2=dict(items)
   rel_items=[('CRR43-02','Disconnect'),('CRR43-05','Alignment'),('CRR43-21','Disconnect')]
   rel1=dict(rel_items); rng.shuffle(rel_items); rel2=dict(rel_items)
   self.assertEqual(E.assess(r1,rel1),E.assess(r2,rel2))
 def test_request_schema_and_engine_agree_on_representative_invalid_cases(self):
  import jsonschema
  schema=json.loads((ROOT/'pfi_assessment_request_schema_v0.4.0.json').read_text())
  bad=[]
  r=all_levels(5); r['CP1']={'state':'numeric','level':5,'path':'capability'}; bad.append({'responses':r})
  r=all_levels(5); r['BL1']={'state':'structural_na','path':'capability'}; bad.append({'responses':r})
  bad.append({'responses':all_levels(5),'relationship_states':{'CRR43-06':['Disconnect']}})
  bad.append({'responses':all_levels(5),'relationship_states':{'CRR43-06':{'state':'Mixed','constituents':['Disconnect','Disconnect']}}})
  for req in bad:
   with self.subTest(req=str(req)[:120]):
    with self.assertRaises(jsonschema.ValidationError): jsonschema.validate(req,schema)
    with self.assertRaises(AssessmentError): E.evaluate_request(req)
