import os, joblib
from .events import get_event

MODEL_PATH = os.getenv("MODEL_PATH", "./models/intent_model.joblib")

def score_event(event_id):
    event = get_event(event_id)
    if not event:
        return {}
    name = event['event_name']
    payload = event.get('payload') or {}
    score = 0.0
    affinity = {}
    if name == 'page_view':
        score += 0.1
    if name == 'heartbeat':
        seconds = payload.get('seconds', 0)
        score += min(1.5, seconds / 60.0)
    if name == 'element_click':
        track = payload.get('track','')
        if track == 'open_configurator':
            score += 1.2
            affinity['interest'] = 'configurator'
        if track.startswith('view_variant'):
            score += 1.0
            affinity['interest'] = track
    if name == 'exit_intent':
        score += 0.2

    if os.path.exists(MODEL_PATH):
        try:
            clf = joblib.load(MODEL_PATH)
            features = [score]
            pred = clf.predict_proba([features])[0][1]
            score = 0.6*score + 0.4*pred
        except Exception:
            pass

    return {"intent_score": float(score), "affinity": affinity}
