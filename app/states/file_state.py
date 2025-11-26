import reflex as rx
from app.models import UploadedFile, AuditLog
from app.states.auth_state import AuthState
from sqlmodel import select
from datetime import datetime
import os


class FileState(rx.State):
    files: list[dict] = []
    is_uploading: bool = False
    upload_progress: int = 0
    upload_status: str = ""
    upload_status_color: str = "text-gray-500"

    @rx.event
    async def load_files(self):
        """Load list of uploaded files."""
        try:
            with rx.session() as session:
                results = session.exec(
                    select(UploadedFile).order_by(UploadedFile.uploaded_at.desc())
                ).all()
                self.files = [
                    {
                        "id": f.id,
                        "filename": f.filename,
                        "original_filename": f.original_filename,
                        "content_type": f.content_type,
                        "size": f"{f.size / 1024 / 1024:.2f} MB",
                        "uploaded_by": f.uploaded_by,
                        "uploaded_at": f.uploaded_at.strftime("%Y-%m-%d %H:%M"),
                    }
                    for f in results
                ]
        except Exception as e:
            import logging

            logging.exception(f"Error loading files: {e}")

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        """Handle secure file upload."""
        auth = await self.get_state(AuthState)
        if not auth.is_authenticated:
            self.upload_status = "Vous devez être connecté pour uploader des fichiers."
            self.upload_status_color = "text-red-500"
            return
        self.is_uploading = True
        uploaded_count = 0
        upload_dir = rx.get_upload_dir()
        upload_dir.mkdir(parents=True, exist_ok=True)
        allowed_types = [
            "application/pdf",
            "image/png",
            "image/jpeg",
            "image/jpg",
            "image/webp",
        ]
        max_size = 10 * 1024 * 1024
        for file in files:
            if file.content_type not in allowed_types and (
                not any(
                    (
                        file.filename.lower().endswith(ext)
                        for ext in [".pdf", ".png", ".jpg", ".jpeg", ".webp"]
                    )
                )
            ):
                self.upload_status = f"Type de fichier non autorisé: {file.filename}"
                self.upload_status_color = "text-red-500"
                continue
            upload_data = await file.read()
            if len(upload_data) > max_size:
                self.upload_status = f"Fichier trop volumineux (>10MB): {file.filename}"
                self.upload_status_color = "text-red-500"
                continue
            import uuid

            ext = os.path.splitext(file.filename)[1]
            secure_filename = f"{uuid.uuid4()}{ext}"
            file_path = upload_dir / secure_filename
            try:
                with open(file_path, "wb") as f:
                    f.write(upload_data)
                with rx.session() as session:
                    new_file = UploadedFile(
                        filename=secure_filename,
                        original_filename=file.filename,
                        content_type=file.content_type or "application/octet-stream",
                        size=len(upload_data),
                        uploaded_by=auth.current_username,
                        uploaded_at=datetime.now(),
                    )
                    session.add(new_file)
                    log = AuditLog(
                        username=auth.current_username,
                        action="UPLOAD_FILE",
                        details=f"File: {file.filename}, Size: {len(upload_data)}",
                        timestamp=datetime.now(),
                    )
                    session.add(log)
                    session.commit()
                uploaded_count += 1
            except Exception as e:
                import logging

                logging.exception(f"Upload error for {file.filename}: {e}")
                self.upload_status = (
                    f"Erreur serveur lors de l'upload de {file.filename}"
                )
                self.upload_status_color = "text-red-500"
                self.is_uploading = False
                return
        self.is_uploading = False
        if uploaded_count > 0:
            self.upload_status = f"{uploaded_count} fichier(s) uploadé(s) avec succès."
            self.upload_status_color = "text-emerald-500"
            return [FileState.load_files]

    @rx.event
    async def delete_file(self, file_id: int, filename: str):
        """Delete file (Admin only)."""
        auth = await self.get_state(AuthState)
        if not auth.is_admin:
            return rx.toast.error("Action non autorisée.")
        try:
            upload_dir = rx.get_upload_dir()
            file_path = upload_dir / filename
            if os.path.exists(file_path):
                os.remove(file_path)
            with rx.session() as session:
                file_record = session.exec(
                    select(UploadedFile).where(UploadedFile.id == file_id)
                ).first()
                if file_record:
                    session.delete(file_record)
                    log = AuditLog(
                        username=auth.current_username,
                        action="DELETE_FILE",
                        details=f"ID: {file_id}, File: {filename}",
                        timestamp=datetime.now(),
                    )
                    session.add(log)
                    session.commit()
            return [FileState.load_files, rx.toast.success("Fichier supprimé.")]
        except Exception as e:
            import logging

            logging.exception(f"Delete error: {e}")
            return rx.toast.error("Erreur lors de la suppression.")