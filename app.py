
import os
from flask import Flask, render_template, jsonify
from config import Config
from database.db import init_app
from engine.nlp_engine import EmbeddingEngine
from engine.faq_matcher import FAQMatcher
from services.faq_service import list_faqs
from routes.chat_routes import chat_bp


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    # Initialize database
    init_app(app)

    # Initialize AI engine and FAQ matcher
    embedding_engine = EmbeddingEngine()
    matcher = FAQMatcher(embedding_engine)

    app.extensions["faq_matcher"] = matcher

    with app.app_context():
        matcher.rebuild(list_faqs())

    # Register only chatbot routes
    app.register_blueprint(chat_bp)

    # Main chatbot homepage
    @app.get("/")
    def index():
        return render_template("index.html")

    # Application health check
    @app.get("/api/health")
    def health():
        return jsonify({
            "status": "ok",
            "version": "1.0.0",
            "ai_model": "sentence-transformers/all-MiniLM-L6-v2",
            "faq_count": len(app.extensions["faq_matcher"]._faq_ids),
            "similarity_threshold": app.config["SIMILARITY_THRESHOLD"],
            "environment": app.config["APP_ENV"]
        })

    # Request size error
    @app.errorhandler(413)
    def request_too_large(_error):
        return jsonify({
            "error": "Request is too large. Maximum request size is 2 MB."
        }), 413

    # Internal server error
    @app.errorhandler(500)
    def internal_error(_error):
        app.logger.exception("Unhandled application error")

        return jsonify({
            "error": "An unexpected server error occurred."
        }), 500

    return app


if __name__ == "__main__":
    application = create_app()

    application.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=application.config["APP_ENV"] == "development"
    )
