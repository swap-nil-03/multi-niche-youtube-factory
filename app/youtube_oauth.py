"""YouTube OAuth/upload adapter placeholder.

Use only an owner-authorized OAuth flow. Never ask for or store Google passwords.
Required upload scope: https://www.googleapis.com/auth/youtube.upload
"""

def get_authorized_youtube_client():
    raise NotImplementedError(
        "Configure Google Cloud OAuth client secrets and complete channel-owner consent."
    )
