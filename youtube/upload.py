import os

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload"
]


def get_youtube_service():

    flow = InstalledAppFlow.from_client_secrets_file(
        "client_secret.json",
        SCOPES
    )

    credentials = flow.run_local_server(
        port=0
    )

    youtube = build(
        "youtube",
        "v3",
        credentials=credentials
    )

    return youtube


def upload_video(
    video_file,
    title,
    description,
    tags
):

    youtube = get_youtube_service()

    request_body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": "28"
        },
        "status": {
            "privacyStatus": "private"
        }
    }

    media_file = MediaFileUpload(
        video_file
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body=request_body,
        media_body=media_file
    )

    response = request.execute()

    print(
        "Video Uploaded Successfully"
    )

    print(
        "Video ID:",
        response["id"]
    )