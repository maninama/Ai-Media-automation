import os

from config.video_config import VIDEO_FORMATS
from moviepy import (
ImageClip,
AudioFileClip,
TextClip,
CompositeVideoClip,
concatenate_videoclips,
config
)

from video.caption_generator import get_caption_text

def create_video(video_type="shorts"):

    config = VIDEO_FORMATS[video_type]

    width = config["width"]
    height = config["height"]

    audio = AudioFileClip(
        "output/audio/voice.mp3"
    )

    duration = audio.duration

    image_folder = "output/images"

    images = sorted([
        os.path.join(image_folder, img)
        for img in os.listdir(image_folder)
        if img.endswith(".jpg")
    ])

    per_image_duration = duration / len(images)

    clips = []

    for image in images:

        clip = (
            ImageClip(image)
            .resized(height=height)
            .with_duration(per_image_duration)
        )

        clips.append(clip)

    video = concatenate_videoclips(
        clips,
        method="compose"
    )

    caption_width = int(width * 0.85)

    if video_type == "shorts":
        caption_y = height - 400
        font_size = 60
    else:
        caption_y = height - 180
        font_size = 50

    caption = TextClip(
        text=get_caption_text(),
        font_size=font_size,
        size=(caption_width, None),
        method="caption"
    )

    caption = (
        caption
        .with_duration(duration)
        .with_position(("center", caption_y))
    )

    final_video = CompositeVideoClip(
        [video, caption],
        size=(width, height)
    )

    final_video = final_video.with_audio(audio)

    os.makedirs(
        "output/videos",
        exist_ok=True
    )

    output_file = (
        f"output/videos/{video_type}_video.mp4"
    )

    final_video.write_videofile(
        output_file,
        fps=24
    )

    print(
        f"{video_type.upper()} Video Generated Successfully"
    )