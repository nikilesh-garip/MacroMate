from flask import Flask, request, jsonify, send_from_directory
import json, os, random

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), "..", "frontend"))

data_file = os.path.join(os.path.dirname(__file__), "..", "recipes.json")
with open(data_file, 'r', encoding='utf-8') as f:
    _recipes = json.load(f)

@app.route('/api/recipes', methods=['POST'])
def recipes():
    body = request.get_json() or {}
    ing = body.get('ingredients', [])
    ing = [i.strip().lower() for i in ing if i]
    res = []
    for r in _recipes:
        tags = [t.lower() for t in r.get('ingredients', [])]
        if not ing or any(x in tags for x in ing):
            res.append(r)
    return jsonify(res)

@app.route('/api/plan', methods=['POST'])
def plan():
    body = request.get_json() or {}
    try:
        cal = int(body.get('calories', 2000))
    except Exception:
        cal = 2000
    macros = body.get('macros')
    splits = {'breakfast':0.25, 'lunch':0.35, 'dinner':0.30, 'snack':0.10}
    plan = {}
    for k,p in splits.items():
        target = int(cal * p)
        cand = sorted(_recipes, key=lambda r: abs(r.get('kcal',300)-target))
        choice = cand[0] if cand else random.choice(_recipes)
        plan[k] = {'target_kcal': target, 'recipe': choice}
    if macros:
        plan['macro_req'] = macros
    return jsonify(plan)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    root = app.static_folder
    if path != "" and os.path.exists(os.path.join(root, path)):
        return send_from_directory(root, path)
    return send_from_directory(root, 'index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
