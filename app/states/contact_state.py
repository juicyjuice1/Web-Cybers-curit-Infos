import reflex as rx
from app.models import ContactMessage
from app.utils import SecurityService


class ContactState(rx.State):
    name: str = ""
    email: str = ""
    message: str = ""
    submit_status: str = ""
    is_success: bool = False
    csrf_token: str = ""
    _last_submission_time: float = 0
    _submission_count: int = 0

    @rx.event
    def ensure_csrf(self):
        """Generate a CSRF token if one doesn't exist."""
        import uuid

        if not self.csrf_token:
            self.csrf_token = str(uuid.uuid4())

    @rx.event
    async def submit_contact(self, form_data: dict):
        """Securely submit a contact message with anti-spam protection."""
        import time
        from app.utils import ValidationService

        if form_data.get("_honey"):
            self.submit_status = "Message envoyé."
            self.is_success = True
            return
        token = form_data.get("csrf_token")
        if not token or token != self.csrf_token:
            self.submit_status = "Erreur de sécurité (CSRF). Rechargez la page."
            self.is_success = False
            return
        current_time = time.time()
        if current_time - self._last_submission_time < 20:
            self.submit_status = "Veuillez patienter avant d'envoyer un autre message."
            self.is_success = False
            return
        self._last_submission_time = current_time
        name = form_data.get("name")
        email = form_data.get("email")
        message = form_data.get("message")
        if not name or not email or (not message):
            self.submit_status = "Tous les champs sont obligatoires."
            self.is_success = False
            return
        if not ValidationService.is_valid_email(email):
            self.submit_status = "Format d'email invalide."
            self.is_success = False
            return
        try:
            safe_name = ValidationService.sanitize_input(name)
            with rx.session() as session:
                new_message = ContactMessage(
                    name=safe_name,
                    email_encrypted=SecurityService.encrypt_data(email),
                    message_encrypted=SecurityService.encrypt_data(message),
                    is_read=False,
                )
                session.add(new_message)
                session.commit()
            self.submit_status = (
                "Message envoyé de manière sécurisée. Nous vous contacterons bientôt."
            )
            self.is_success = True
        except Exception as e:
            import logging

            logging.exception(f"Contact submission error: {e}")
            self.submit_status = "Erreur lors de l'envoi du message. Le service est temporairement indisponible."
            self.is_success = False