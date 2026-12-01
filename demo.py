from security import *
import json
if __name__ == "__main__":
    print(json.dumps({'baseline': evaluate(baseline), 'guarded': evaluate(guarded)}, indent=2))
