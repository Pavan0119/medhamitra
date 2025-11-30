class SchedulingAgent:
    def __init__(self, db):
        self.db = db

    def schedule(self, req):
        teacher_id = req["teacher_id"]
        learner_id = req["learner_id"]
        proposed = req["proposed_slots"]

        teacher = self.db.get_profile(teacher_id)
        learner = self.db.get_profile(learner_id)

        if not teacher or not learner:
            return {"status": "error", "message": "Profile not found"}

        for slot in proposed:
            if slot in teacher["availability"] and slot in learner["availability"]:
                session = self.db.create_session(teacher_id, learner_id, slot)
                return {"status": "scheduled", "session": session}

        return {"status": "no_overlap"}
