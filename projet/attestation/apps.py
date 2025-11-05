from django.apps import AppConfig                                      # Import de la classe de base AppConfig

class AttestationConfig(AppConfig):                                    # Classe de configuration de l'application
    default_auto_field = 'django.db.models.BigAutoField'               # Type de champ auto-incrémenté par défaut (recommandé pour PostgreSQL)
    name = 'attestation'                                               # Nom de l'app : DOIT ÊTRE 'attestation' (correspond au dossier et à INSTALLED_APPS)