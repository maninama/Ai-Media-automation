from video.moviepy_generator import create_video

video_type = input(
    "Enter video type (shorts/normal): "
).lower()

if video_type not in [
    "shorts",
    "normal"
]:
    print("Invalid video type")
else:
    create_video(video_type)