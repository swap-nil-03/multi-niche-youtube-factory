from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from app.config import settings
SCOPES=["https://www.googleapis.com/auth/youtube.upload"]

def get_authorized_youtube_client():
    secrets,token=Path(settings.youtube_client_secrets_file),Path(settings.youtube_token_file)
    if not secrets.is_file(): raise RuntimeError("Google OAuth client secrets file is missing. Configure locally; never commit it.")
    credentials=Credentials.from_authorized_user_file(str(token),SCOPES) if token.is_file() else None
    if credentials and credentials.expired and credentials.refresh_token: credentials.refresh(Request())
    if not credentials or not credentials.valid:
        flow=InstalledAppFlow.from_client_secrets_file(str(secrets),SCOPES)
        credentials=flow.run_local_server(port=0,access_type="offline",prompt="consent")
        token.write_text(credentials.to_json(),encoding="utf-8")
    return build("youtube","v3",credentials=credentials)

def upload_private_video(video_path: str,title: str,description: str,tags: list[str]|None=None) -> dict:
    path=Path(video_path).resolve(); outputs=(Path(settings.media_dir)/"outputs").resolve()
    try: path.relative_to(outputs)
    except ValueError: raise ValueError("Only rendered files inside media/outputs can be uploaded.")
    if not path.is_file() or path.suffix.lower()!=".mp4": raise ValueError("A rendered MP4 file is required.")
    youtube=get_authorized_youtube_client()
    body={"snippet":{"title":title[:100],"description":description[:5000],"tags":(tags or [])[:500],"categoryId":"22"},
          "status":{"privacyStatus":"private","selfDeclaredMadeForKids":False}}
    request=youtube.videos().insert(part="snippet,status",body=body,media_body=MediaFileUpload(str(path),chunksize=-1,resumable=True))
    response=None
    while response is None: _,response=request.next_chunk()
    return {"video_id":response.get("id"),"privacy_status":response.get("status",{}).get("privacyStatus","private")}
