import json

with open(r'C:\Users\hardi\.gemini\antigravity\brain\7189b797-f104-4410-b586-401027c377c8\.system_generated\logs\transcript.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        if 'matchingInsuranceCols' in line:
            data = json.loads(line)
            c = data.get('content', '')
            for part in c.split('```json'):
                if 'colsCount' in part:
                    raw_json = part.split('```')[0].strip()
                    parsed = json.loads(raw_json)
                    for col in parsed['matchingInsuranceCols']:
                        if 'only' in col.lower() or 'plan' in col.lower():
                            print(f"{repr(col)} (length={len(col)})")
