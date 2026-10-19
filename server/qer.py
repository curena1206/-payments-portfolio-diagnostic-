from __future__ import annotations

from typing import Any, Callable


ResponseMap = dict[str, dict[str, Any]]
Predicate = Callable[[ResponseMap], str | list[str]]
PREDICATE_CATALOG_VERSION = "PFI_QER_Production_Predicate_Candidate_Registry_v0.2.0"
PREDICATE_CATALOG_SHA256 = "906c7404c9f1d142b48667e48d9e3e0509c66abe562ab2d82a8e042c311ac792"


def _level(responses: ResponseMap, construct_id: str) -> int | None:
    response = responses[construct_id]
    return response["level"] if response["state"] == "numeric" else None


def _intentional(responses: ResponseMap, construct_id: str) -> bool:
    return responses[construct_id].get("path") == "intentional_choice"


def _high(value: int | None, minimum: int = 3) -> bool:
    return value is not None and value >= minimum


def _low(value: int | None) -> bool:
    return value is not None and value <= 1


def _state(alignment: bool, disconnect: bool) -> str:
    if disconnect:
        return "Disconnect"
    if alignment:
        return "Alignment"
    return "none"


def _r01(r: ResponseMap) -> str:
    cp1, cp2, ns1 = (_level(r, key) for key in ("CP1", "CP2", "NS1"))
    if _intentional(r, "NS1"):
        return "none"
    return _state(
        _high(cp1, 4) and _high(cp2) and _high(ns1),
        (_high(cp1, 4) and (_low(cp2) or _low(ns1))) or (_high(cp2) and _high(ns1) and _low(cp1)),
    )


def _r02(r: ResponseMap) -> str:
    cp4, cp5, cg6 = (_level(r, key) for key in ("CP4", "CP5", "CG6"))
    return _state(
        _high(cg6, 4) and (_high(cp4, 4) or _high(cp5, 4)),
        ((_high(cp4) or _high(cp5)) and _low(cg6)) or (_high(cg6, 4) and _low(cp4) and _low(cp5)),
    )


def _paired(r: ResponseMap, left: str, right: str, *, alignment: bool = True) -> str:
    a, b = _level(r, left), _level(r, right)
    return _state(alignment and _high(a) and _high(b), (_high(a) and _low(b)) or (_high(b) and _low(a)))


def _r04(r: ResponseMap) -> str:
    cp3, rm2, mc5 = (_level(r, key) for key in ("CP3", "RM2", "MC5"))
    return _state(
        _high(cp3, 4) and _high(rm2) and _high(mc5),
        (_high(cp3, 4) and (_low(rm2) or _low(mc5))) or (_high(rm2) and _high(mc5) and _low(cp3)),
    )


def _r05(r: ResponseMap) -> str:
    gm1, gm2, gm3 = (_level(r, key) for key in ("GM1", "GM2", "GM3"))
    return _state(
        _high(gm1) and _high(gm2) and _high(gm3),
        (_high(gm2) and (_low(gm1) or _low(gm3))) or (_high(gm1) and _high(gm3) and _low(gm2)),
    )


def _r06(r: ResponseMap) -> str:
    gm4, gm5, pe4 = (_level(r, key) for key in ("GM4", "GM5", "PE4"))
    return _state(
        _high(gm4) and _high(gm5) and _high(pe4),
        (_high(gm4) and (_low(gm5) or _low(pe4))) or (_high(gm5) and _high(pe4) and _low(gm4)),
    )


def _r10(r: ResponseMap) -> str:
    rm1, rm5, mc1 = (_level(r, key) for key in ("RM1", "RM5", "MC1"))
    return _state(
        _high(rm1) and _high(rm5) and _high(mc1),
        (_high(mc1) and (_low(rm1) or _low(rm5))) or (_high(rm1) and _high(rm5) and _low(mc1)),
    )


def _r11(r: ResponseMap) -> str:
    pe6, bl3, mc2 = (_level(r, key) for key in ("PE6", "BL3", "MC2"))
    return _state(
        _high(pe6) and _high(bl3, 4) and _high(mc2),
        (_high(pe6) and _low(bl3)) or (_high(bl3) and _low(pe6)),
    )


def _r12(r: ResponseMap) -> str:
    bl1, bl2, bl4 = (_level(r, key) for key in ("BL1", "BL2", "BL4"))
    if bl1 is None or bl2 is None:
        return "none"
    return _state(
        _high(bl1) and _high(bl2) and _high(bl4),
        (_high(bl1) and _high(bl2) and _low(bl4)) or (_high(bl4) and (_low(bl1) or _low(bl2))),
    )


def _r14(r: ResponseMap) -> str:
    mc1, mc3, mc5 = (_level(r, key) for key in ("MC1", "MC3", "MC5"))
    return _state(
        _high(mc1) and _high(mc3) and _high(mc5),
        (_high(mc1) and _high(mc3) and _low(mc5)) or (_high(mc5) and _low(mc1)),
    )


def _r15(r: ResponseMap) -> str:
    mc2, mc4, mc5 = (_level(r, key) for key in ("MC2", "MC4", "MC5"))
    return _state(
        _high(mc2) and _high(mc4) and _high(mc5),
        (_high(mc2) and _high(mc4) and _low(mc5)) or (_high(mc5) and _low(mc2)),
    )


def _r16(r: ResponseMap) -> str:
    if _intentional(r, "NS2"):
        return "none"
    return _paired(r, "NS2", "GM4")


def _r17(r: ResponseMap) -> str | list[str]:
    if _intentional(r, "NS3"):
        return "none"
    ns3 = _level(r, "NS3")
    pair_states = []
    for construct_id, alignment_minimum in (("PE1", 4), ("RM6", 4), ("GM4", 3)):
        other = _level(r, construct_id)
        alignment = _high(ns3, alignment_minimum) and _high(other)
        disconnect = (_high(ns3) and _low(other)) or (_high(other) and _low(ns3))
        state = _state(alignment, disconnect)
        if state != "none":
            pair_states.append(state)
    distinct = set(pair_states)
    if distinct == {"Disconnect", "Alignment"}:
        return ["Disconnect", "Alignment"]
    if "Disconnect" in distinct:
        return "Disconnect"
    if "Alignment" in distinct:
        return "Alignment"
    return "none"


def _r18(r: ResponseMap) -> str:
    pe2, pe7, gm2 = (_level(r, key) for key in ("PE2", "PE7", "GM2"))
    return _state(
        _high(gm2, 4) and (_high(pe2) or _high(pe7)),
        ((_high(pe2) or _high(pe7)) and _low(gm2)) or (_high(gm2, 4) and _low(pe2) and _low(pe7)),
    )


def _r19(r: ResponseMap) -> str:
    pe5, cp4, cg6 = (_level(r, key) for key in ("PE5", "CP4", "CG6"))
    return _state(
        _high(pe5, 4) and _high(cp4, 4) and _high(cg6),
        ((_high(pe5) or _high(cp4)) and _low(cg6)) or (_high(cg6, 4) and _low(pe5) and _low(cp4)),
    )


def _r20(r: ResponseMap) -> str:
    cg1, cg2 = _level(r, "CG1"), _level(r, "CG2")
    return _state(cg1 == 5 and _high(cg2, 4), _high(cg1) and _low(cg2))


def _r21(r: ResponseMap) -> str:
    cg1, cg3, cg5 = (_level(r, key) for key in ("CG1", "CG3", "CG5"))
    return _state(
        _high(cg1, 4) and _high(cg3) and _high(cg5),
        (_high(cg1) and _high(cg3) and _low(cg5)) or (_high(cg1) and _high(cg5) and _low(cg3)),
    )


def _r23(r: ResponseMap) -> str:
    pe3, gm3 = _level(r, "PE3"), _level(r, "GM3")
    return _state(_high(pe3, 4) and _high(gm3), (_high(pe3, 4) and _low(gm3)) or (_high(gm3) and _low(pe3)))


PREDICATES: dict[str, Predicate] = {
    "CRR43-01": _r01,
    "CRR43-02": _r02,
    "CRR43-03": lambda r: _paired(r, "CP6", "GM3"),
    "CRR43-04": _r04,
    "CRR43-05": _r05,
    "CRR43-06": _r06,
    "CRR43-07": lambda r: _paired(r, "RM1", "RM3", alignment=False),
    "CRR43-08": lambda r: _paired(r, "RM2", "RM5"),
    "CRR43-09": lambda _r: "none",
    "CRR43-10": _r10,
    "CRR43-11": _r11,
    "CRR43-12": _r12,
    "CRR43-13": lambda _r: "none",
    "CRR43-14": _r14,
    "CRR43-15": _r15,
    "CRR43-16": _r16,
    "CRR43-17": _r17,
    "CRR43-18": _r18,
    "CRR43-19": _r19,
    "CRR43-20": _r20,
    "CRR43-21": _r21,
    "CRR43-22": lambda _r: "none",
    "CRR43-23": _r23,
}


def evaluate_relationship_states(responses: ResponseMap) -> dict[str, str | list[str]]:
    """Evaluate the approved CRR43 production predicates from governed response states.

    Every relationship is emitted explicitly. Unmatched, inapplicable and deliberately
    neutral configurations fail closed to ``none``; no score, wording or presentation
    data participates in qualification.
    """

    return {relationship_id: predicate(responses) for relationship_id, predicate in PREDICATES.items()}


def _atomic_output_ids(relationship_id: str, state: str, responses: ResponseMap) -> list[str]:
    """Bind a qualified relationship direction to its approved stable QERO identities."""

    number = relationship_id.removeprefix("CRR43-")
    if state == "Alignment":
        return [f"QERO-{number}-A01"]
    if state != "Disconnect":
        return []
    x = {construct_id: _level(responses, construct_id) for construct_id in responses}
    selectors: dict[str, list[tuple[str, bool]]] = {
        "CRR43-01": [("QERO-01-D02", _high(x["CP1"], 4) and _low(x["CP2"])), ("QERO-01-D03", _high(x["CP1"], 4) and _low(x["NS1"])), ("QERO-01-D04", _high(x["CP2"]) and _high(x["NS1"]) and _low(x["CP1"]))],
        "CRR43-02": [("QERO-02-D02", _high(x["CP4"]) and _low(x["CG6"])), ("QERO-02-D03", _high(x["CP5"]) and _low(x["CG6"])), ("QERO-02-D04", _high(x["CG6"], 4) and _low(x["CP4"]) and _low(x["CP5"]))],
        "CRR43-03": [("QERO-03-D02", _high(x["CP6"]) and _low(x["GM3"])), ("QERO-03-D03", _high(x["GM3"]) and _low(x["CP6"]))],
        "CRR43-04": [("QERO-04-D02", _high(x["CP3"], 4) and _low(x["RM2"])), ("QERO-04-D03", _high(x["CP3"], 4) and _low(x["MC5"])), ("QERO-04-D04", _high(x["RM2"]) and _high(x["MC5"]) and _low(x["CP3"]))],
        "CRR43-05": [("QERO-05-D02", _high(x["GM2"]) and _low(x["GM1"])), ("QERO-05-D03", _high(x["GM2"]) and _low(x["GM3"])), ("QERO-05-D04", _high(x["GM1"]) and _high(x["GM3"]) and _low(x["GM2"]))],
        "CRR43-06": [("QERO-06-D02", _high(x["GM4"]) and _low(x["GM5"])), ("QERO-06-D03", _high(x["GM4"]) and _low(x["PE4"])), ("QERO-06-D04", _high(x["GM5"]) and _high(x["PE4"]) and _low(x["GM4"]))],
        "CRR43-07": [("QERO-07-D01", _high(x["RM1"]) and _low(x["RM3"])), ("QERO-07-D02", _high(x["RM3"]) and _low(x["RM1"]))],
        "CRR43-08": [("QERO-08-D02", _high(x["RM2"]) and _low(x["RM5"])), ("QERO-08-D03", _high(x["RM5"]) and _low(x["RM2"]))],
        "CRR43-10": [("QERO-10-D02", _high(x["MC1"]) and _low(x["RM1"])), ("QERO-10-D03", _high(x["MC1"]) and _low(x["RM5"])), ("QERO-10-D04", _high(x["RM1"]) and _high(x["RM5"]) and _low(x["MC1"]))],
        "CRR43-11": [("QERO-11-D02", _high(x["PE6"]) and _low(x["BL3"])), ("QERO-11-D03", _high(x["BL3"]) and _low(x["PE6"]))],
        "CRR43-12": [("QERO-12-D02", _high(x["BL1"]) and _high(x["BL2"]) and _low(x["BL4"])), ("QERO-12-D03", _high(x["BL4"]) and _low(x["BL1"])), ("QERO-12-D04", _high(x["BL4"]) and _low(x["BL2"]))],
        "CRR43-14": [("QERO-14-D02", _high(x["MC1"]) and _high(x["MC3"]) and _low(x["MC5"])), ("QERO-14-D03", _high(x["MC5"]) and _low(x["MC1"]))],
        "CRR43-15": [("QERO-15-D02", _high(x["MC2"]) and _high(x["MC4"]) and _low(x["MC5"])), ("QERO-15-D03", _high(x["MC5"]) and _low(x["MC2"]))],
        "CRR43-16": [("QERO-16-D02", _high(x["NS2"]) and _low(x["GM4"])), ("QERO-16-D03", _high(x["GM4"]) and _low(x["NS2"]))],
        "CRR43-18": [("QERO-18-D02", _high(x["PE2"]) and _low(x["GM2"])), ("QERO-18-D03", _high(x["PE7"]) and _low(x["GM2"])), ("QERO-18-D04", _high(x["GM2"], 4) and _low(x["PE2"]) and _low(x["PE7"]))],
        "CRR43-19": [("QERO-19-D02", _high(x["PE5"]) and _low(x["CG6"])), ("QERO-19-D03", _high(x["CP4"]) and _low(x["CG6"])), ("QERO-19-D04", _high(x["CG6"], 4) and _low(x["PE5"]) and _low(x["CP4"]))],
        "CRR43-20": [("QERO-20-D02", _high(x["CG1"]) and _low(x["CG2"]))],
        "CRR43-21": [("QERO-21-D02", _high(x["CG1"]) and _high(x["CG3"]) and _low(x["CG5"])), ("QERO-21-D03", _high(x["CG1"]) and _high(x["CG5"]) and _low(x["CG3"]))],
        "CRR43-23": [("QERO-23-D02", _high(x["PE3"], 4) and _low(x["GM3"])), ("QERO-23-D03", _high(x["GM3"]) and _low(x["PE3"]))],
    }
    return [output_id for output_id, qualifies in selectors.get(relationship_id, []) if qualifies]


def evaluate_qualified_outputs(responses: ResponseMap) -> list[dict[str, str]]:
    """Return stable approved output identities for every qualified QER direction."""

    states = evaluate_relationship_states(responses)
    qualified: list[dict[str, str]] = []
    for relationship_id, raw_state in states.items():
        if relationship_id == "CRR43-17":
            if _intentional(responses, "NS3"):
                continue
            ns3 = _level(responses, "NS3")
            for proposition_id, paired, alignment_minimum, output_ids in (
                ("QERP-17-A1", "PE1", 4, ("QERO-17-A01", "QERO-17-D02", "QERO-17-D03")),
                ("QERP-17-A2", "RM6", 4, ("QERO-17-A04", "QERO-17-D05", "QERO-17-D06")),
                ("QERP-17-A3", "GM4", 3, ("QERO-17-A07", "QERO-17-D08", "QERO-17-D09")),
            ):
                other = _level(responses, paired)
                if _high(ns3, alignment_minimum) and _high(other):
                    output_id, state = output_ids[0], "Alignment"
                elif _high(ns3) and _low(other):
                    output_id, state = output_ids[1], "Disconnect"
                elif _high(other) and _low(ns3):
                    output_id, state = output_ids[2], "Disconnect"
                else:
                    continue
                qualified.append({"relationship_id": relationship_id, "relationship_state": state, "output_id": output_id, "proposition_id": proposition_id})
            continue
        state = raw_state if isinstance(raw_state, str) else "none"
        for output_id in _atomic_output_ids(relationship_id, state, responses):
            qualified.append({"relationship_id": relationship_id, "relationship_state": state, "output_id": output_id})
    return qualified
