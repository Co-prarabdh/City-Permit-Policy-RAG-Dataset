from __future__ import annotations

import json
import random
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).parent
RAW = ROOT / "raw"
RAW.mkdir(parents=True, exist_ok=True)


POLICIES = [
    {
        "section_id": "CPM-101",
        "title": "Minor Residential Interior Alterations",
        "text": "Interior work in a one-family or two-family dwelling qualifies for the Standard Residential Review track when no structural members are modified, no new dwelling units are created, and no protected features are affected. Required documents are an owner authorization form, a scope narrative, and existing-condition photographs. The service target is 12 business days.",
        "track": "standard_residential",
        "documents": ["owner_authorization", "scope_narrative", "existing_condition_photos"],
        "flags": [],
        "offices": ["building_review"],
        "sla": 12,
    },
    {
        "section_id": "CPM-112",
        "title": "Structural Work Trigger",
        "text": "Any permit application proposing removal, relocation, replacement, or reinforcement of beams, columns, bearing walls, roof framing, floor joists, foundations, or lateral-force systems must enter Structural Review. Required documents are stamped structural drawings, structural calculations, and a special inspection statement. The service target is 25 business days.",
        "track": "structural_review",
        "documents": ["stamped_structural_drawings", "structural_calculations", "special_inspection_statement"],
        "flags": ["structural"],
        "offices": ["structural_engineering"],
        "sla": 25,
    },
    {
        "section_id": "CPM-118",
        "title": "Roof Replacement Without Structural Changes",
        "text": "Roof covering replacement that does not alter slope, framing, drainage, occupancy, fire rating, or rooftop equipment remains eligible for Standard Residential Review. Required documents are product specifications, roof area diagram, and contractor license certification. The service target is 10 business days.",
        "track": "standard_residential",
        "documents": ["product_specifications", "roof_area_diagram", "contractor_license_certification"],
        "flags": [],
        "offices": ["building_review"],
        "sla": 10,
    },
    {
        "section_id": "CPM-124",
        "title": "Solar Photovoltaic Installations",
        "text": "Rooftop solar photovoltaic installations require Energy and Electrical Review. If panels add more than 4 pounds per square foot or change roof framing, Structural Review also applies. Required documents are an electrical one-line diagram, equipment cut sheets, roof layout, and load certification. The base service target is 18 business days.",
        "track": "energy_electrical_review",
        "documents": ["electrical_one_line", "equipment_cut_sheets", "roof_layout", "load_certification"],
        "flags": ["energy", "electrical"],
        "offices": ["energy_office", "electrical_review"],
        "sla": 18,
    },
    {
        "section_id": "CPM-131",
        "title": "Commercial Tenant Improvements",
        "text": "Tenant improvement work in commercial occupancy enters Commercial Alteration Review. Required documents are architectural floor plans, life-safety plans, occupancy statement, accessibility checklist, and mechanical-electrical-plumbing schedules when systems are affected. The service target is 22 business days.",
        "track": "commercial_alteration_review",
        "documents": ["architectural_floor_plans", "life_safety_plans", "occupancy_statement", "accessibility_checklist"],
        "flags": ["commercial"],
        "offices": ["commercial_plan_review"],
        "sla": 22,
    },
    {
        "section_id": "CPM-137",
        "title": "Change of Occupancy",
        "text": "A change from one occupancy group to another requires Occupancy Review even if construction is limited. Required documents are proposed occupancy classification, exiting analysis, occupant load calculation, and fire protection narrative. The service target is 28 business days.",
        "track": "occupancy_review",
        "documents": ["occupancy_classification", "exiting_analysis", "occupant_load_calculation", "fire_protection_narrative"],
        "flags": ["occupancy_change"],
        "offices": ["building_review", "fire_marshal"],
        "sla": 28,
    },
    {
        "section_id": "CPM-143",
        "title": "Food Service Establishments",
        "text": "Restaurants, cafes, commissaries, and commercial kitchens require Health Department Review when food preparation, dishwashing, grease handling, or customer dining areas are created or modified. Required documents are kitchen equipment plans, plumbing fixture schedule, grease control details, and health operations narrative. The service target is 30 business days.",
        "track": "health_department_review",
        "documents": ["kitchen_equipment_plans", "plumbing_fixture_schedule", "grease_control_details", "health_operations_narrative"],
        "flags": ["food_service"],
        "offices": ["health_department"],
        "sla": 30,
    },
    {
        "section_id": "CPM-151",
        "title": "Historic District Review",
        "text": "Exterior work visible from a public right of way on a property inside a historic district must be referred to Historic Preservation Review before building approval. Required documents are facade photographs, materials schedule, window or door details when applicable, and a historic compatibility narrative. The service target is 35 business days.",
        "track": "historic_preservation_review",
        "documents": ["facade_photographs", "materials_schedule", "historic_compatibility_narrative"],
        "flags": ["historic"],
        "offices": ["historic_preservation"],
        "sla": 35,
    },
    {
        "section_id": "CPM-158",
        "title": "Flood Hazard Area",
        "text": "Projects on parcels in a mapped flood hazard area require Floodplain Review when work affects ground floor elevation, mechanical equipment placement, foundations, or site grading. Required documents are an elevation certificate, floodproofing narrative, site grading plan, and equipment elevation diagram. The service target is 32 business days.",
        "track": "floodplain_review",
        "documents": ["elevation_certificate", "floodproofing_narrative", "site_grading_plan", "equipment_elevation_diagram"],
        "flags": ["flood_zone"],
        "offices": ["floodplain_manager"],
        "sla": 32,
    },
    {
        "section_id": "CPM-166",
        "title": "Public Notice Requirement",
        "text": "A permit requires Public Notice Review when it proposes demolition of a primary structure, rooftop mechanical equipment visible from adjacent residential parcels, late-night commercial assembly use, or work requiring a zoning variance. Required documents are a public notice packet, adjacent owner list, posting affidavit, and zoning narrative. The service target is 40 business days.",
        "track": "public_notice_review",
        "documents": ["public_notice_packet", "adjacent_owner_list", "posting_affidavit", "zoning_narrative"],
        "flags": ["public_notice"],
        "offices": ["zoning_office", "public_notice_unit"],
        "sla": 40,
    },
    {
        "section_id": "CPM-174",
        "title": "Demolition Review",
        "text": "Full demolition, partial demolition of a primary building, or removal of more than 50 percent of exterior walls requires Demolition Review. Required documents are a demolition plan, utility disconnect letters, waste management plan, and site safety plan. The service target is 30 business days.",
        "track": "demolition_review",
        "documents": ["demolition_plan", "utility_disconnect_letters", "waste_management_plan", "site_safety_plan"],
        "flags": ["demolition"],
        "offices": ["building_review", "site_safety"],
        "sla": 30,
    },
    {
        "section_id": "CPM-181",
        "title": "Accessibility Alterations",
        "text": "Alterations to public entrances, restrooms, service counters, parking, routes, or assembly seating require Accessibility Review. Required documents are an accessibility checklist, accessible route plan, fixture mounting details, and door clearance diagrams. The service target is 24 business days.",
        "track": "accessibility_review",
        "documents": ["accessibility_checklist", "accessible_route_plan", "fixture_mounting_details", "door_clearance_diagrams"],
        "flags": ["accessibility"],
        "offices": ["accessibility_review"],
        "sla": 24,
    },
    {
        "section_id": "CPM-188",
        "title": "Mechanical Equipment Replacement",
        "text": "Replacement of mechanical equipment requires Mechanical Review when equipment capacity increases, fuel type changes, rooftop units are added, or ventilation paths are modified. Required documents are mechanical schedules, equipment cut sheets, ventilation diagram, and noise compliance statement for rooftop units. The service target is 20 business days.",
        "track": "mechanical_review",
        "documents": ["mechanical_schedules", "equipment_cut_sheets", "ventilation_diagram", "noise_compliance_statement"],
        "flags": ["mechanical"],
        "offices": ["mechanical_review"],
        "sla": 20,
    },
    {
        "section_id": "CPM-196",
        "title": "Electrical Service Upgrades",
        "text": "Electrical service upgrades, new panels, standby generators, and service capacity increases require Electrical Review. Required documents are an electrical one-line diagram, panel schedule, load calculation, and utility coordination note. The service target is 18 business days.",
        "track": "electrical_review",
        "documents": ["electrical_one_line", "panel_schedule", "load_calculation", "utility_coordination_note"],
        "flags": ["electrical"],
        "offices": ["electrical_review"],
        "sla": 18,
    },
    {
        "section_id": "CPM-204",
        "title": "Expedited Review Limits",
        "text": "Expedited review may be requested for eligible Standard Residential Review and roof replacement applications. Expedited review is not available for demolition, historic preservation, floodplain, change of occupancy, public notice, or food service applications. Eligible expedited submissions must include an expedited review request form. The expedited service target is 6 business days.",
        "track": "expedited_review",
        "documents": ["expedited_review_request_form"],
        "flags": ["expedited_requested"],
        "offices": ["intake_coordination"],
        "sla": 6,
    },
    {
        "section_id": "CPM-211",
        "title": "Incomplete Intake Holds",
        "text": "Applications missing required drawings, owner authorization, contractor license certification, or the discipline-specific forms listed in this manual must be placed on Intake Hold before technical review. The applicant must receive a deficiency notice listing missing documents. Intake Hold has no service target until the applicant cures the deficiency.",
        "track": "intake_hold",
        "documents": ["deficiency_notice"],
        "flags": ["incomplete_intake"],
        "offices": ["permit_intake"],
        "sla": 0,
    },
]


SCENARIOS = [
    ("kitchen remodel in a two-family dwelling with no bearing wall work", ["CPM-101"], []),
    ("remove a bearing wall and install a steel beam in a townhouse", ["CPM-112"], []),
    ("replace roof shingles without changing framing or equipment", ["CPM-118"], []),
    ("install rooftop solar panels with standard load certification", ["CPM-124"], []),
    ("build out a retail tenant suite with new partitions and exit signs", ["CPM-131"], []),
    ("convert a warehouse bay into a small assembly hall", ["CPM-137"], []),
    ("open a cafe with new kitchen equipment and grease interceptor", ["CPM-143"], []),
    ("replace storefront windows on a parcel in a historic district", ["CPM-151"], []),
    ("raise mechanical equipment above flood elevation in a flood zone", ["CPM-158"], []),
    ("demolish a detached primary structure", ["CPM-174", "CPM-166"], []),
    ("modify restrooms and service counter in a public shop", ["CPM-181", "CPM-131"], []),
    ("replace rooftop HVAC units with higher capacity equipment", ["CPM-188"], []),
    ("upgrade electrical service and add a standby generator", ["CPM-196"], []),
    ("minor interior paint and cabinet replacement requesting expedited review", ["CPM-101", "CPM-204"], []),
    ("restaurant tenant improvement in a historic storefront", ["CPM-143", "CPM-151", "CPM-131"], []),
    ("solar installation that reinforces roof framing", ["CPM-124", "CPM-112"], []),
    ("commercial tenant work with missing stamped drawings", ["CPM-131", "CPM-211"], ["incomplete_intake"]),
    ("zoning variance for rooftop mechanical equipment visible to residences", ["CPM-166", "CPM-188"], []),
    ("foundation repair in mapped flood hazard area", ["CPM-112", "CPM-158"], []),
    ("change restaurant space to retail with no kitchen use", ["CPM-137", "CPM-131"], []),
]


QUESTION_TEMPLATES = [
    "Which review track, documents, and policy citations apply?",
    "Determine the required review path and cite the controlling policy sections.",
    "What should intake require before this application proceeds?",
    "List the applicable review track, required documents, risk flags, and citations.",
]


def merge_answer(section_ids: list[str], extra_flags: list[str]) -> dict:
    selected = [p for p in POLICIES if p["section_id"] in section_ids]
    track = selected[-1]["track"]
    documents = sorted({doc for p in selected for doc in p["documents"]})
    flags = sorted({flag for p in selected for flag in p["flags"]}.union(extra_flags))
    offices = sorted({office for p in selected for office in p["offices"]})
    sla = max(p["sla"] for p in selected)
    if "CPM-211" in section_ids:
        track = "intake_hold"
        sla = 0
    return {
        "review_track": track,
        "required_documents": documents,
        "risk_flags": flags,
        "escalation_offices": offices,
        "sla_business_days": int(sla),
        "cited_sections": section_ids,
    }


def main() -> None:
    random.seed(91357)
    policy_rows = [
        {
            "section_id": p["section_id"],
            "section_title": p["title"],
            "policy_text": p["text"],
        }
        for p in POLICIES
    ]
    case_rows = []
    neighborhoods = ["Northgate", "Riverside", "Old Market", "Hillcrest", "Bay Flats"]
    applicants = ["homeowner", "licensed contractor", "architect", "developer", "tenant"]

    for idx in range(360):
        scenario, section_ids, extra_flags = random.choice(SCENARIOS)
        estimated_cost = random.choice([8500, 18000, 42000, 96000, 185000, 410000])
        neighborhood = random.choice(neighborhoods)
        applicant = random.choice(applicants)
        summary = (
            f"Application {idx + 1} is submitted by a {applicant} in {neighborhood}. "
            f"The scope is to {scenario}. Estimated project cost is ${estimated_cost:,}. "
            f"The applicant asks intake to identify the controlling permit policy requirements."
        )
        answer = merge_answer(section_ids, extra_flags)
        case_rows.append(
            {
                "case_id": f"CASE-{idx + 1:04d}",
                "application_summary": summary,
                "question": random.choice(QUESTION_TEMPLATES),
                "answer_json": json.dumps(answer, sort_keys=True),
            }
        )

    pd.DataFrame(policy_rows).to_csv(RAW / "policy_sections.csv", index=False)
    pd.DataFrame(case_rows).to_csv(RAW / "cases.csv", index=False)


if __name__ == "__main__":
    main()
