import json

def progress_calculator(total_sesion,completed_session):
    progress = (completed_session/total_sesion) * 100
    return progress

def write_json(filepath,data):
    with open(filepath,"w") as file:
        json.dump(data,file,indent=4)

def load_subjects():
    with open("subjects.json","r") as file:
        return json.load(file)


def get_candidates():
    loaded_data = load_subjects()
    candidates = {}
    for ind,key in enumerate(loaded_data):
        print(f"{ind+1}. {key}")
        candidates[ind+1] = key

    return candidates