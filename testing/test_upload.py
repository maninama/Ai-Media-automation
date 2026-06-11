from youtube.upload import upload_video

video_type = input(
    "Enter video type (shorts/normal): "
).lower()

video_path = (
    f"output/videos/{video_type}_video.mp4"
)

upload_video(
    video_file=video_path,
    title="AI Startup Raises $10M",
    description="...",
    tags=["AI", "Startup"]
)