import shutil, subprocess
from pathlib import Path
from openai import OpenAI
from app.config import settings

BASE = Path(settings.media_dir).resolve()
ASSETS = (BASE / "assets").resolve()
OUTPUTS = (BASE / "outputs").resolve()

def _stamp(seconds: float) -> str:
    ms=int(seconds*1000); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def render_video(script: str, language: str, format: str, asset_names: list[str], output_name: str) -> str:
    if not settings.openai_api_key: raise RuntimeError("OPENAI_API_KEY is not configured for voice generation.")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"): raise RuntimeError("FFmpeg and FFprobe must be installed on the worker.")
    ASSETS.mkdir(parents=True,exist_ok=True); OUTPUTS.mkdir(parents=True,exist_ok=True)
    if not asset_names: raise RuntimeError("Add licensed/original images to media/assets and provide filenames.")
    images=[]
    for name in asset_names:
        if Path(name).name != name: raise ValueError("Asset names must be plain filenames inside media/assets.")
        path=(ASSETS/name).resolve()
        try: path.relative_to(ASSETS)
        except ValueError: raise ValueError("Invalid asset path.")
        if not path.is_file() or path.suffix.lower() not in {".jpg",".jpeg",".png",".webp"}: raise ValueError(f"Unsupported or missing image asset: {name}")
        images.append(path)
    safe=Path(output_name).stem
    if not safe or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for c in safe): raise ValueError("output_name may contain only letters, numbers, hyphens and underscores.")
    work=OUTPUTS/safe; work.mkdir(parents=True,exist_ok=True)
    audio,srt,listing=work/"voice.mp3",work/"captions.srt",work/"images.txt"
    video=OUTPUTS/f"{safe}.mp4"
    client=OpenAI(api_key=settings.openai_api_key)
    with client.audio.speech.with_streaming_response.create(model=settings.tts_model,voice=settings.tts_voice,input=script) as response:
        response.stream_to_file(audio)
    probe=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(audio)],check=True,capture_output=True,text=True)
    duration=max(float(probe.stdout.strip()),1.0); per=max(duration/len(images),1.0)
    with listing.open("w",encoding="utf-8") as f:
        for image in images: f.write(f"file '{image.as_posix()}'\nduration {per:.3f}\n")
        f.write(f"file '{images[-1].as_posix()}'\n")
    words=script.split(); chunks=[words[i:i+8] for i in range(0,len(words),8)]
    with srt.open("w",encoding="utf-8") as f:
        for i,chunk in enumerate(chunks):
            start=duration*i/max(len(chunks),1); end=duration*(i+1)/max(len(chunks),1)
            f.write(f"{i+1}\n{_stamp(start)} --> {_stamp(end)}\n{' '.join(chunk)}\n\n")
    width,height=(1080,1920) if format=="short" else (1920,1080)
    vf=f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1,subtitles={srt.as_posix()}"
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listing),"-i",str(audio),"-vf",vf,"-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(video)],check=True,capture_output=True,text=True)
    return str(video)
