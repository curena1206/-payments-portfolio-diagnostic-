from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal, ROUND_FLOOR
import json, re
from pathlib import Path

class RegistryError(ValueError): pass
class AssessmentError(ValueError): pass

@dataclass(frozen=True)
class Response:
    construct_id: str
    state: str  # numeric | structural_na
    level: int | None = None
    path: str | None = None  # capability | intentional_choice | None

class PFIEngine:
    """Deterministic Phase 2 core. It evaluates governed predicates; it does not invent semantic qualification."""
    def __init__(self, registry_path):
        self.registry_path=Path(registry_path)
        self.r=json.loads(self.registry_path.read_text(encoding='utf-8'))
        self._index(); self.validate_registry()

    def _index(self):
        self.constructs={x['id']:x for x in self.r['constructs']}
        self.construct_order=[x['id'] for x in self.r['constructs']]
        self.dimensions={x['code']:x for x in self.r['dimensions']}
        self.relationships={x['id']:x for x in self.r['relationships']}
        self.relationship_order=[x['id'] for x in self.r['relationships']]
        self.topics={x['id']:x for x in self.r['topics']}
        self.mds={x['id']:x for x in self.r['management_determinations']}
        self.direct_by_construct={x['construct_id']:x for x in self.r['etr_direct']}
        self.rel_by_crr={}
        for x in self.r['etr_relational']: self.rel_by_crr.setdefault(x['relationship_id'],[]).append(x)
        self.weights={x['dimension']:Decimal(str(x['published_weight_percent']))/Decimal('100') for x in self.r['weights']}

    def validate_registry(self):
        expected={'dimensions':8,'constructs':43,'relationships':23,'topics':24,'management_determinations':62,'etr_direct':43,'etr_relational':48,'es4_configurations':10}
        for k,n in expected.items():
            if len(self.r[k])!=n: raise RegistryError(f'{k}: expected {n}, got {len(self.r[k])}')
        if len(self.r['etr_direct'])+len(self.r['etr_relational'])+len(self.r['es4_configurations']) != 101:
            raise RegistryError('governed ETR edge count must equal 101')
        for k,idkey in [('constructs','id'),('relationships','id'),('topics','id'),('management_determinations','id'),('etr_direct','id'),('etr_relational','id'),('es4_configurations','id')]:
            ids=[x[idkey] for x in self.r[k]]
            if len(ids)!=len(set(ids)): raise RegistryError(f'duplicate IDs in {k}')
        if set(self.weights)!=set(self.dimensions):
            raise RegistryError('weights must bind exactly once to all 8 dimensions')
        if len(self.r.get('weights',[]))!=8 or len({x.get('dimension') for x in self.r.get('weights',[])})!=8:
            raise RegistryError('weights must contain 8 unique dimension bindings')
        for rel in self.r['relationships']:
            if not rel.get('constructs') or len(rel['constructs'])<2:
                raise RegistryError(f'{rel["id"]}: relationship must contain at least two constructs')
            bad=[cid for cid in rel['constructs'] if cid not in self.constructs]
            if bad: raise RegistryError(f'{rel["id"]}: unknown construct(s) {bad}')
        for c in self.r['constructs']:
            if c.get('dimension_code') not in self.dimensions: raise RegistryError(f'{c["id"]}: unknown dimension {c.get("dimension_code")}')
            a=c.get('response_anchors',[])
            if [x['level'] for x in a] != list(range(6)): raise RegistryError(f'{c["id"]}: anchors must be 0..5')
            if any(not isinstance(x.get('text'),str) or not x['text'].strip() for x in a): raise RegistryError(f'{c["id"]}: blank response anchor')
        if set(self.direct_by_construct)!=set(self.constructs) or len(self.direct_by_construct)!=43:
            raise RegistryError('direct ETR must bind exactly once to every construct')
        for md in self.r['management_determinations']:
            if not md.get('label','').strip(): raise RegistryError(f'{md["id"]}: blank MD label')
            if md.get('topic_id') not in self.topics: raise RegistryError(f'{md["id"]}: unknown Topic')
        for e in self.r['etr_direct']:
            self._refs(e['construct_id'],e['topic_id'],e['md_id'])
        for e in self.r['etr_relational']:
            if e['relationship_id'] not in self.relationships: raise RegistryError(f'bad CRR ref {e["id"]}')
            self._refs(None,e['topic_id'],e['md_id'])
        for e in self.r['es4_configurations']:
            for c in e['constructs']:
                if c not in self.constructs: raise RegistryError(f'bad ES4 construct {c}')
            self._refs(None,e['topic_id'],e['md_id'])
        if sum(self.weights.values()) != Decimal('1.000000'):
            raise RegistryError(f'weights sum to {sum(self.weights.values())}')
        bands=sorted((int(x['min_published']),int(x['max_published']),x['classification']) for x in self.r['classifications'])
        if not bands or bands[0][0]!=0 or bands[-1][1]!=100:
            raise RegistryError('classification bands must cover published results 0..100')
        expected_start=0
        for lo,hi,_ in bands:
            if lo!=expected_start or hi<lo:
                raise RegistryError('classification bands must be contiguous and non-overlapping')
            expected_start=hi+1
        if expected_start!=101:
            raise RegistryError('classification bands must end at 100')
        return True

    def _refs(self,c,t,m):
        if c and c not in self.constructs: raise RegistryError(f'bad construct {c}')
        if t not in self.topics: raise RegistryError(f'bad topic {t}')
        if m not in self.mds: raise RegistryError(f'bad MD {m}')
        if self.mds[m]['topic_id'] != t: raise RegistryError(f'MD/topic mismatch {m} {t}')

    @staticmethod
    def publish_midpoint_exceedance(value: Decimal) -> int:
        lo=int(value.to_integral_value(rounding=ROUND_FLOOR)); frac=value-Decimal(lo)
        return lo+1 if frac > Decimal('0.5') else lo

    def classify(self,published:int)->str:
        for b in self.r['classifications']:
            if int(b['min_published']) <= published <= int(b['max_published']): return b['classification']
        raise AssessmentError(f'published result outside bands: {published}')

    def _normalize_responses(self, raw):
        if not isinstance(raw, dict):
            raise AssessmentError('responses must be a mapping keyed by the 43 canonical construct IDs')
        if set(raw)!=set(self.constructs):
            missing=sorted(set(self.constructs)-set(raw)); extra=sorted(set(raw)-set(self.constructs))
            raise AssessmentError(f'assessment must contain all 43 constructs; missing={missing}; extra={extra}')
        out={}
        for cid in self.construct_order:
            val=raw[cid]
            if isinstance(val,bool):
                raise AssessmentError(f'{cid}: boolean is not a numeric response')
            if isinstance(val,int):
                resp=Response(cid,'numeric',val,None)
            elif isinstance(val,dict):
                allowed={'state','level','path'}
                extra=set(val)-allowed
                if extra:
                    raise AssessmentError(f'{cid}: unknown response field(s): {sorted(extra)}')
                if 'state' not in val:
                    raise AssessmentError(f'{cid}: response object must explicitly declare state')
                state=val.get('state')
                if state=='numeric' and 'level' not in val:
                    raise AssessmentError(f'{cid}: numeric response object requires level')
                resp=Response(cid,state,val.get('level'),val.get('path'))
            else:
                raise AssessmentError(f'{cid}: invalid response')
            if resp.state=='numeric':
                if isinstance(resp.level,bool) or not isinstance(resp.level,int) or not 0<=resp.level<=5:
                    raise AssessmentError(f'{cid}: numeric level must be integer 0..5')
            elif resp.state=='structural_na':
                if cid not in ('BL1','BL2'):
                    raise AssessmentError(f'{cid}: structural N/A not authorized')
                if resp.level is not None:
                    raise AssessmentError(f'{cid}: N/A cannot carry numeric level')
            else:
                raise AssessmentError(f'{cid}: unknown state {resp.state}')
            if resp.path is not None:
                if resp.state!='numeric':
                    raise AssessmentError(f'{cid}: path metadata requires a numeric governed anchor')
                if resp.path not in ('capability','intentional_choice'):
                    raise AssessmentError(f'{cid}: unknown path {resp.path}')
                ic_eligible='IC-ELIGIBLE' in self.constructs[cid].get('intentional_choice_path','')
                if not ic_eligible:
                    raise AssessmentError(f'{cid}: path metadata is not authorized for this construct')
                if resp.path=='intentional_choice' and resp.level < 3:
                    raise AssessmentError(f'{cid}: Intentional Choice cannot recode Level 0/1/2; select the governed numeric anchor that actually describes the evidence')
            out[cid]=resp
        return out

    def _qes(self,responses):
        q=[]
        for cid in self.construct_order:
            resp=responses[cid]
            c=self.constructs[cid]
            anchor=None
            if resp.state=='numeric': anchor=c['response_anchors'][resp.level]['text']
            q.append({'construct_id':cid,'dimension_code':c['dimension_code'],'response_state':resp.state,'level':resp.level,'path':resp.path,'anchor_text':anchor,'inference_boundary':c['inference_boundary']})
        return q

    def _dimensions(self,responses):
        result={}
        for dim in self.dimensions:
            vals=[Decimal(responses[cid].level) for cid,c in self.constructs.items() if c['dimension_code']==dim and responses[cid].state=='numeric']
            # Structural N/A is excluded from the applicable construct mean. Intentional Choice is path metadata on a governed numeric anchor, not a seventh score.
            if not vals: raise AssessmentError(f'{dim}: no numeric applicable constructs')
            result[dim]=(sum(vals)/Decimal(len(vals)))*Decimal('20')
        return result

    def _signals(self,responses):
        sig=[]
        for cid in self.construct_order:
            resp=responses[cid]
            if resp.state!='numeric': continue
            trig=self.constructs[cid].get('visibility_trigger','')
            if resp.level==0 and 'SRI: Level 0' in trig:
                sig.append({'source':'ES-1S','construct_id':cid,'level':0})
            if resp.level in (0,1) and 'ULV: Levels 0–1' in trig:
                sig.append({'source':'ES-1U','construct_id':cid,'level':resp.level})
        return sig

    def _eval_es4(self,responses):
        active=[]
        for cfg in self.r['es4_configurations']:
            # Every configured constituent must be applicable and exactly Level 2.
            if not all(responses[c].state=='numeric' and responses[c].level==2 for c in cfg['constructs']):
                continue
            predicate=cfg.get('activation_predicate','')
            # Two authored configurations contain explicit IC exclusions. These are semantic
            # predicate terms, not presentation rules, and therefore must be enforced here.
            blocked=False
            for cid in cfg['constructs']:
                if f'{cid} not Intentional Choice' in predicate and responses[cid].path=='intentional_choice':
                    blocked=True; break
            if not blocked:
                active.append(cfg)
        return active

    def _normalize_relationship_states(self, relationship_states, responses):
        """Normalize explicitly-qualified QER states. The engine never infers these states from scores.

        Accepted forms:
        - "Disconnect" / "Alignment" / "none"
        - ["Disconnect", "Alignment"] for an IR-M-style split state
        - {"state":"Mixed","constituents":[{"state":"Disconnect"},{"state":"Alignment"}]}
        
        Structural N/A on any constituent construct terminates the dependent relationship.
        """
        if not isinstance(relationship_states,dict): raise AssessmentError('relationship_states must be a mapping')
        unknown=set(relationship_states)-set(self.relationships)
        if unknown: raise AssessmentError(f'unknown relationship(s): {sorted(unknown)}')
        out=[]
        for rid in self.relationship_order:
            if rid not in relationship_states: continue
            raw=relationship_states[rid]
            rel=self.relationships[rid]
            na=[cid for cid in rel['constructs'] if responses[cid].state=='structural_na']
            if na:
                out.append({'relationship_id':rid,'relationship_state':'Terminated','reason':'structural_na','terminated_by':na,'routeable_disconnect':False})
                continue
            if isinstance(raw,str):
                states=[{'state':raw}]
                parent=None
            elif isinstance(raw,(list,tuple)):
                if len(raw)<2:
                    raise AssessmentError(f'{rid}: split relationship state requires at least two explicit constituents')
                states=[x if isinstance(x,dict) else {'state':x} for x in raw]
                parent='Mixed'
            elif isinstance(raw,dict):
                st=str(raw.get('state','')).strip()
                if st.lower()=='mixed':
                    extra=set(raw)-{'state','constituents'}
                    if extra:
                        raise AssessmentError(f'{rid}: unknown Mixed field(s): {sorted(extra)}')
                    cons=raw.get('constituents')
                    if not isinstance(cons,list) or len(cons)<2:
                        raise AssessmentError(f'{rid}: Mixed requires at least two explicit constituents')
                    states=[x if isinstance(x,dict) else {'state':x} for x in cons]
                    parent='Mixed'
                else:
                    extra=set(raw)-{'state'}
                    if extra:
                        raise AssessmentError(f'{rid}: unknown relationship state field(s): {sorted(extra)}')
                    states=[raw]; parent=None
            else:
                raise AssessmentError(f'{rid}: invalid relationship state object')
            seen=[]
            for i,item in enumerate(states):
                if not isinstance(item,dict):
                    raise AssessmentError(f'{rid}: relationship constituent must be an object or canonical state string')
                extra=set(item)-{'state'}
                if extra:
                    raise AssessmentError(f'{rid}: unknown relationship constituent field(s): {sorted(extra)}')
                st=str(item.get('state','')).strip().lower()
                if st not in ('disconnect','alignment','none'):
                    raise AssessmentError(f'{rid}: unsupported relationship state {item.get("state")}; use Disconnect, Alignment, none, or explicit Mixed constituents')
                normalized=st.title() if st!='none' else 'None'
                seen.append(normalized)
                out.append({
                    'relationship_id':rid,
                    'relationship_state':normalized,
                    'parent_state':parent,
                    'constituent_index':i if parent else None,
                    'routeable_disconnect':st=='disconnect',
                    'authorized_relational_object':rel['authorized_relational_object'],
                    'inference_boundary':rel['inference_boundary'],
                })
            if parent=='Mixed' and not ({'Disconnect','Alignment'} <= set(seen)):
                raise AssessmentError(f'{rid}: Mixed must preserve at least one Disconnect and one Alignment constituent; no netting/blending permitted')
        return out

    def _route(self,signals,qer_evaluations,es4):
        raw=[]
        # Multiple ES-1 signal types on same construct intentionally create multiple provenance chains to one candidate.
        for s in signals:
            e=self.direct_by_construct[s['construct_id']]
            raw.append(self._candidate(e['topic_id'],e['md_id'],{'source_family':s['source'],'source_id':s['construct_id'],'route_id':e['id'],'level':s['level']}))
        for q in qer_evaluations:
            if not q.get('routeable_disconnect'):
                continue
            rid=q['relationship_id']
            for e in self.rel_by_crr.get(rid,[]):
                raw.append(self._candidate(e['topic_id'],e['md_id'],{
                    'source_family':'ES-2','source_id':rid,'route_id':e['id'],
                    'relationship_state':'Disconnect',
                    'parent_state':q.get('parent_state'),
                    'constituent_index':q.get('constituent_index'),
                }))
        for cfg in es4:
            raw.append(self._candidate(cfg['topic_id'],cfg['md_id'],{'source_family':'ES-4','source_id':cfg['id'],'route_id':cfg['id'],'constructs':cfg['constructs']}))
        merged={}
        for c in raw:
            key=(c['topic_id'],c['md_id'])
            if key not in merged:
                merged[key]=c
            else:
                merged[key]['provenance'].extend(c['provenance'])
        # Canonical output order is deterministic but non-evaluative: Topic ID, then MD ID.
        return [merged[k] for k in sorted(merged)]

    def _candidate(self,t,m,p):
        return {'topic_id':t,'topic_name':self.topics[t]['name'],'md_id':m,'md_label':self.mds[m]['label'],'unresolved_determination':self.mds[m]['unresolved_determination'],'boundary_ceiling':self.mds[m]['boundary_ceiling'],'provenance':[p]}

    def evaluate_request(self, request):
        """Stable Phase 2 request entry point for API/UI adapters.

        The engine accepts only assessment data and explicitly-qualified relationship states.
        Presentation metadata is intentionally outside this semantic contract.
        """
        if not isinstance(request,dict): raise AssessmentError('request must be an object')
        allowed={'responses','relationship_states'}
        extra=set(request)-allowed
        if extra: raise AssessmentError(f'unknown request field(s): {sorted(extra)}')
        if 'responses' not in request: raise AssessmentError('request.responses is required')
        return self.assess(request['responses'],request.get('relationship_states'))

    def assess(self, responses, relationship_states=None):
        if relationship_states is None:
            relationship_states={}
        elif not isinstance(relationship_states,dict):
            raise AssessmentError('relationship_states must be a mapping')
        rs=self._normalize_responses(responses)
        qes=self._qes(rs)
        dims=self._dimensions(rs)
        composite=sum(dims[d]*self.weights[d] for d in self.weights)
        published=self.publish_midpoint_exceedance(composite)
        signals=self._signals(rs)
        es4=self._eval_es4(rs)
        qer=self._normalize_relationship_states(relationship_states,rs)
        agenda=self._route(signals,qer,es4)
        return {
            'engine_version':'0.4.0',
            'registry_version':self.r['registry_version'],
            'dimension_results':{k:float(v) for k,v in dims.items()},
            'composite_full_precision':float(composite),
            'published_result':published,
            'classification':self.classify(published),
            'qes':qes,
            'signals':signals,
            'qer_evaluations':qer,
            'active_es4':[x['id'] for x in es4],
            'examination_agenda':agenda,
        }

    def score_from_dimensions(self, dimension_results):
        if not isinstance(dimension_results,dict) or set(dimension_results)!=set(self.weights):
            raise AssessmentError('must supply all 8 dimension results')
        vals={}
        for k,v in dimension_results.items():
            if isinstance(v,bool):
                raise AssessmentError(f'{k}: dimension result must be numeric 0..100')
            try:
                d=Decimal(str(v))
            except Exception as exc:
                raise AssessmentError(f'{k}: dimension result must be numeric 0..100') from exc
            if not d.is_finite() or d < 0 or d > 100:
                raise AssessmentError(f'{k}: dimension result must be finite and within 0..100')
            vals[k]=d
        comp=sum(vals[d]*self.weights[d] for d in self.weights)
        pub=self.publish_midpoint_exceedance(comp)
        return {'composite_full_precision':float(comp),'published_result':pub,'classification':self.classify(pub)}
