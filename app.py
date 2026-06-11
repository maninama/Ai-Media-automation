from research.research_engine import generate_research
from llm.script_generator import generate_script
from voice.voice_generator import generate_voice
from images.image_downloader import download_images
from video.moviepy_generator import create_video
from youtube.upload import upload_video


def main():

    print("\n===================================")
    print("AI MEDIA AUTOMATION PIPELINE")
    print("===================================\n")

    topic = input(
        "Enter Topic: "
    ).strip()

    video_type = input(
        "Video Type (shorts/normal): "
    ).strip().lower()

    if video_type not in [
        "shorts",
        "normal"
    ]:

        print(
            "\nInvalid Video Type!"
        )

        return

    try:

        print(
            "\n[1/6] Researching Topic..."
        )

        research = generate_research(
            topic
        )

        if research is None:

            print(
                "\nResearch Failed!"
            )

            return

        print(
            "\n[2/6] Generating Script..."
        )

        generate_script(
            topic
        )

        print(
            "\n[3/6] Generating Voice..."
        )

        generate_voice()

        print(
            "\n[4/6] Downloading Media..."
        )

        download_images()

        print(
            "\n[5/6] Generating Video..."
        )

        create_video(
            video_type
        )

        video_path = (
            f"output/videos/"
            f"{video_type}_video.mp4"
        )

        print(
            "\n[6/6] Uploading To YouTube..."
        )

        upload_video(
            video_file=video_path,
            title=topic,
            description=f"""
{topic}

Generated using AI Media Platform

#AI
#Automation
#YouTube
""",
            tags=[
                "AI",
                "Automation",
                "Technology",
                topic
            ]
        )

        print(
            "\n==================================="
        )

        print(
            "PIPELINE COMPLETED SUCCESSFULLY"
        )

        print(
            "===================================\n"
        )

    except Exception as e:

        print(
            "\nPIPELINE FAILED!"
        )

        print(
            f"\nError: {e}"
        )


if __name__ == "__main__":
    main()