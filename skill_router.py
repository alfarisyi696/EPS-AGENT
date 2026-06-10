class SkillRouter:
    def __init__(self, skills: list):
        self.skills = skills

    def match(self, user_input: str) -> dict | None:
        text = user_input.lower()
        for skill in self.skills:
            for trigger in skill["triggers"]:
                if trigger in text:
                    return skill
        return None
