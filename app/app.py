import reflex as rx
import logging
from app.pages.news_page import news_page
from app.pages.recommendations_page import recommendations_page
from app.pages.signup_page import signup_page
from app.pages.contact_page import contact_page
from app.pages.privacy_page import privacy_page
from app.pages.files_page import files_page
from sqlmodel import SQLModel, create_engine
from app.models import User, NewsArticle, ContactMessage, UploadedFile, AuditLog


def db_init():
    try:
        engine = create_engine("sqlite:///reflex.db")
        SQLModel.metadata.create_all(engine)
    except Exception as e:
        logging.exception(f"Database initialization failed: {e}")


db_init()
app = rx.App(
    theme=rx.theme(appearance="light", accent_color="jade"),
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap"
    ],
    head_components=[
        rx.el.meta(name="viewport", content="width=device-width, initial-scale=1"),
        rx.el.meta(
            http_equiv="Content-Security-Policy",
            content="default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https://api.dicebear.com; script-src 'self' 'unsafe-eval' 'unsafe-inline'; connect-src 'self' ws:",
        ),
        rx.el.meta(name="referrer", content="strict-origin-when-cross-origin"),
    ],
)
app.add_page(news_page, route="/", title="Actualités Cybersécurité")
app.add_page(
    recommendations_page, route="/recommendations", title="Recommandations de Sécurité"
)
app.add_page(files_page, route="/files", title="Gestion Fichiers")
app.add_page(signup_page, route="/signup", title="Inscription Sécurisée")
app.add_page(contact_page, route="/contact", title="Contact Chiffré")
app.add_page(privacy_page, route="/privacy", title="Politique de Confidentialité")