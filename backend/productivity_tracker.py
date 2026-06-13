import time

class ProductivityTracker:

    def __init__(self):

        # total focused seconds
        self.focus_time = 0

        # total distracted seconds
        self.distraction_time = 0

        # phone detection count
        self.phone_count = 0

        # last update time
        self.last_time = time.time()

    def update(self, phone_detected, face_detected=True):

        current_time = time.time()

        # time difference
        elapsed = current_time - self.last_time

        # update timer
        self.last_time = current_time

        # distraction logic
        if phone_detected or not face_detected:

            self.distraction_time += elapsed

        else:
            self.focus_time += elapsed

    def increment_phone_count(self):

        self.phone_count += 1

    def show_stats(self):

        total_time = self.focus_time + self.distraction_time

        if total_time > 0:
            productivity = (
                self.focus_time / total_time
            ) * 100
        else:
            productivity = 0
    
    def get_productivity_score(self):

        total_time = self.focus_time + self.distraction_time

        if total_time > 0:
            productivity = (
                self.focus_time / total_time
            ) * 100

        else:
            productivity = 0

        return productivity

        print("\n========= PRODUCTIVITY REPORT =========")
        print(f"Focus Time: {self.focus_time:.1f} sec")
        print(f"Distraction Time: {self.distraction_time:.1f} sec")
        print(f"Phone Detections: {self.phone_count}")
        print(f"Productivity Score: {productivity:.1f}%")