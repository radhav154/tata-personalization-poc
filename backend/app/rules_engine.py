import os, yaml
from .events import get_event

RULES_FILE = os.getenv("RULES_FILE", "./rules.yml")

def load_rules():
    if not os.path.exists(RULES_FILE):
        return [
            {
              "id":"price_time",
              "condition": {"event_name":"page_view","url_contains":"price","min_seconds":30},
              "action": {"cta":"show_emi_calculator","priority":10, "send_to_crm": False}
            },
            {
              "id":"configurator",
              "condition":{"event_name":"element_click","track":"open_configurator"},
              "action":{"cta":"download_custom_brochure","priority":9, "send_to_crm": False}
            },
            {
              "id":"exit_variant",
              "condition":{"event_name":"exit_intent","url_contains":"variant"},
              "action":{"cta":"test_drive_offer","priority":8, "send_to_crm": True,
                        "lead_payload":{"source":"website_exit_intent","reason":"variant_exit"}}
            }
        ]
    with open(RULES_FILE,'r') as f:
        return yaml.safe_load(f)

RULES = load_rules()

def match_condition(event, cond):
    if cond.get("event_name") and cond["event_name"] != event["event_name"]:
        return False
    if cond.get("url_contains") and cond["url_contains"] not in (event.get("url","")):
        return False
    if cond.get("track") and cond["track"] != (event.get("payload") or {}).get("track"):
        return False
    if cond.get("min_seconds"):
        seconds = (event.get("payload") or {}).get("seconds", 0)
        if seconds < cond["min_seconds"]:
            return False
    return True

def evaluate_rules(event_id, score_result):
    event = get_event(event_id)
    if not event: return None
    matches = []
    for r in RULES:
        cond = r.get("condition",{})
        if match_condition(event, cond):
            action = r.get("action",{})
            matches.append((r.get("id"), action))
    if not matches:
        intent = score_result.get("intent_score", 0)
        if intent > 1.0:
            return {"cta":"request_contact_form","priority":1, "send_to_crm": True,
                    "lead_payload":{"source":"auto_intent", "score": intent}}
        return None
    # return highest priority (first for PoC)
    return matches[0][1]
