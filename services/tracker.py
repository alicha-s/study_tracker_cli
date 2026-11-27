import json
from pathlib import Path
import sys
import utils.tracker_tools as tracker_tools
from utils.console import force_clear_console

class Tracker:
    def __init__(self):
        cwd = Path.cwd()
        self.filepath = cwd / "subjects.json"
        if not self.filepath.exists():
            with open("subjects.json","w") as file:
                json.dump({},file,indent=4)

    def add_subject(self):
        subject = input("Input subject: ").strip()

        if not subject:
            print("Subject can not be empty")
            return

        subject_code = input("Input subject code: ").strip()

        if not subject_code:
            print("Subject can not be empty")
            return

        loaded_data = tracker_tools.load_subjects()

        if subject in loaded_data:
            print("This subject already exists")
            return

        while True:
            try:
                total_session = int(input("Input number of total sessions for this subject: ").strip())
                break
            except ValueError:
                print("Input number only")
        
        loaded_data[subject] = {"Subject Code": subject_code,
                                "Progress": 0,
                                "Total Session":total_session, 
                                "Completed Session":0}
        
        tracker_tools.write_json(self.filepath,loaded_data)



    def show_subjects(self):
        loaded_data = tracker_tools.load_subjects()
        count = 0
        for k,v in loaded_data.items():
            count += 1
            progress = tracker_tools.progress_calculator(v['Total Session'],v['Completed Session'])
            print(
                f"{count}. \n"
                f"Subject: {k}\n"
                f"Subject Code: {v['Subject Code']}\n"
                f"Total Session: {v['Total Session']}\n"
                f"Completed Session: {v['Completed Session']}\n"
                f"Progress: {progress:.2f}%"
                )

    def remove_subject(self):
        loaded_data = tracker_tools.load_subjects()
        candidate = self.get_candidates(loaded_data)

        num = int(input("Input number of subject you want to remove: "))
        remove_target = candidate[num]
        del loaded_data[remove_target]

        tracker_tools.write_json(self.filepath,loaded_data)

    def add_study_session(self):
        loaded_data = tracker_tools.load_subjects()
        candidate = tracker_tools.get_candidates()

        num = int(input("Input number of subject you want to add study session: "))
        add_target = candidate[num]
        session = float(input("Input number of session you finished study: "))
        loaded_data[add_target]["Completed Session"] = session

        tracker_tools.write_json(self.filepath,loaded_data)


    def edit_study_session(self):
        loaded_data = tracker_tools.load_subjects()
        self.show_subjects()
        candidates = {}
        for ind,key in enumerate(loaded_data):
            candidates[ind+1] = key

        target_subject = int(input("Please enter subject you want to edit: "))

        force_clear_console()
        
        print(
            f"1. Subject: {candidates[target_subject]}\n"
            f"2. Subject Code: {loaded_data[candidates[target_subject]]['Subject Code']}\n"
            f"3. Total Session: {loaded_data[candidates[target_subject]]['Total Session']}\n"
            f"4. Completed Session: {loaded_data[candidates[target_subject]]['Completed Session']}\n")

        edit_target = int(input("Which data do you want to edit: "))

        match edit_target:
            case 1:
                print(f"Old data: {candidates[target_subject]}")
                new_data = input("Enter new data: ").strip()
                loaded_data[new_data] = loaded_data.pop(candidates[target_subject])
            case 2:
                print(f"Old data: {loaded_data[candidates[target_subject]]['Subject Code']}")
                new_data = input("Enter new data: ").strip().upper()
                loaded_data[candidates[target_subject]]['Subject Code'] = new_data
            case 3:
                print(f"Old data: {loaded_data[candidates[target_subject]]['Total Session']}")
                new_data = int(input("Enter new data: "))
                loaded_data[candidates[target_subject]]['Total Session'] = new_data

        tracker_tools.write_json(self.filepath,loaded_data)

        

    def show_study_history(self):
        print("show study history")

    def exit(self):
        sys.exit(0)

    