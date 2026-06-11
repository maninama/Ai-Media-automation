import os
import json
import shutil
import requests

from config.settings import PEXELS_API_KEY


def download_images():

    with open(
        "output/scripts/script.json",
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    # Delete old images
    if os.path.exists(
        "output/images"
    ):
        shutil.rmtree(
            "output/images"
        )

    os.makedirs(
        "output/images",
        exist_ok=True
    )

    queries = [
        data.get(
            "scene_1_visual",
            ""
        ),
        data.get(
            "scene_2_visual",
            ""
        ),
        data.get(
            "scene_3_visual",
            ""
        )
    ]

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    image_count = 1

    for query in queries:

        query = (
            query
            .lower()
            .strip()
        )

        if not query:
            continue

        print(
            f"\nSearching: {query}"
        )

        url = (
            "https://api.pexels.com/v1/search"
            f"?query={query}"
            "&per_page=3"
        )

        try:

            response = requests.get(
                url,
                headers=headers,
                timeout=20
            )

            response.raise_for_status()

            result = response.json()

            photos = result.get(
                "photos",
                []
            )

            if not photos:

                print(
                    f"No results for: {query}"
                )

                continue

            for photo in photos:

                try:

                    image_url = photo[
                        "src"
                    ][
                        "large"
                    ]

                    image_data = requests.get(
                        image_url,
                        timeout=20
                    ).content

                    image_path = (
                        f"output/images/"
                        f"image_{image_count}.jpg"
                    )

                    with open(
                        image_path,
                        "wb"
                    ) as img_file:

                        img_file.write(
                            image_data
                        )

                    print(
                        f"Downloaded "
                        f"image_{image_count}.jpg"
                    )

                    image_count += 1

                except Exception as e:

                    print(
                        f"Image Error: {e}"
                    )

        except Exception as e:

            print(
                f"Search Error: {e}"
            )

    print(
        "\n================================"
    )

    print(
        f"Total Images: "
        f"{image_count - 1}"
    )

    print(
        "Images Downloaded Successfully"
    )

    print(
        "================================"
    )