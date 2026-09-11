# Bounded Governing Conflict: AL2-RM

## State
All six Revenue & Monetization constructs are Level 2:
RM1=RM2=RM3=RM4=RM5=RM6=L2. No SRI, ULV or QER is independently qualified.

## Governing registry predicates
- E4-04: RM1=L2 AND RM3=L2 -> ET43-07 + MD43-018.
- E4-05: RM2=L2 AND RM5=L2 -> ET43-08 + MD43-020.

Under ordinary exact-predicate evaluation, both predicates are true.

## Conflicting regression language
Action 6D.4 states that AL2-RM creates "exactly one ES-4 candidate" through E4-04 and fixture F-12 says E4-04 -> MD43-018.
Action 6D.6 S-02 states "E4-04 only".

No explicit rule in the governing registry says that E4-04 suppresses E4-05 in this state, that E4-05 is mutually exclusive with E4-04, or that AL2-RM receives special precedence behavior. The governing architecture otherwise rejects hidden count/density/score suppression.

## Implementation disposition
The engine currently evaluates the authored predicates literally and therefore activates both E4-04 and E4-05. The historical S-02 expectation is retained as an executable expected-failure regression until bounded authority resolves one of two possibilities:

1. Registry-governing interpretation: both E4-04 and E4-05 activate. Update F-12/S-02 narrative regression text.
2. AL2-RM exception interpretation: E4-04 only. Author an explicit deterministic suppression/precedence predicate explaining why E4-05 is inactive in this exact state.

No runtime guess or editorial repair is authorized.
