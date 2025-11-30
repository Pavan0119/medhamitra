class Database:
    def __init__(self):
        self.profiles = {}
        self.sessions = []
        self.session_id = 1

    def update_profile(self, user_id, profile):
        self.profiles[user_id] = profile

    def get_profile(self, user_id):
        return self.profiles.get(user_id, None)

    def create_session(self, teacher, learner, slot):
        session = {
            "id": self.session_id,
            "teacher": teacher,
            "learner": learner,
            "slot": slot
        }
        self.sessions.append(session)
        self.session_id += 1
        return session
