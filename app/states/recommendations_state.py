import reflex as rx


class RecommendationsState(rx.State):
    checklist: dict[str, bool] = {
        "mfa": False,
        "backup": False,
        "updates": False,
        "pwd_mgr": False,
        "antivirus": False,
        "phishing": False,
    }
    score: int = 0
    level: str = "Débutant"
    level_color: str = "text-red-500"
    selected_tab: str = "individuals"

    @rx.event
    def toggle_check(self, item: str):
        self.checklist[item] = not self.checklist[item]
        self.calculate_score()

    @rx.event
    def calculate_score(self):
        total = len(self.checklist)
        checked = sum((1 for v in self.checklist.values() if v))
        self.score = int(checked / total * 100)
        if self.score >= 80:
            self.level = "Expert"
            self.level_color = "text-emerald-500"
        elif self.score >= 50:
            self.level = "Intermédiaire"
            self.level_color = "text-orange-500"
        else:
            self.level = "Débutant"
            self.level_color = "text-red-500"

    @rx.event
    def set_tab(self, tab: str):
        self.selected_tab = tab