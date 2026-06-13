import csv
import os
from datetime import datetime

def save_report(
    focus_time,
    distraction_time,
    phone_count,
    productivity_score
):

    # create data folder if not exists
    os.makedirs("data", exist_ok=True)

    file_path = "data/productivity_reports.csv"

    # check if file exists
    file_exists = os.path.isfile(file_path)

    # current date and time
    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # open csv file
    with open(file_path, mode="a", newline="") as file:

        writer = csv.writer(file)

        # header row
        if not file_exists:

            writer.writerow([
                "Date",
                "Focus Time",
                "Distraction Time",
                "Phone Detections",
                "Productivity Score"
            ])

        # data row
        writer.writerow([
            current_time,
            round(focus_time, 1),
            round(distraction_time, 1),
            phone_count,
            round(productivity_score, 1)
        ])

    print("Report saved successfully 😤")