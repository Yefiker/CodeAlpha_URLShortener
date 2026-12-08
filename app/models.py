from app.database import db

class URL(db.Model):
    __tablename__ = "urls"

    id = db.Column(db.Integer, primary_key=True)
    short_code = db.Column(db.String(10), unique=True, nullable=False)
    original_url = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f"<URL {self.short_code} -> {self.original_url}>"