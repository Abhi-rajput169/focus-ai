class FocusAgent:

    def analyze(
        self,
        productivity_score,
        phone_count,
        distraction_time
    ):

        # excellent focus
        if productivity_score >= 80:

            return (
                "Great focus! Keep going!"
            )

        # very low focus
        elif productivity_score < 40:

            return (
                "Very Low Focus! "
                "Put your phone away"
            )

        # too much phone usage
        elif phone_count >= 5:

            return (
                "Too much phone usage detected!"
            )

        # distraction increasing
        elif distraction_time > 30:

            return (
                "Stay focused bro!"
            )

        # normal state
        else:

            return (
                "You are doing fine."
            )