# -*- coding: utf-8 -*-
"""Videos of the Gallery (college, 2 January 2027).

Short videos sent by the college are made smaller and kept with the website (src/assets/video/<file>.mp4, with its cover
<file>.jpg), so they use none of the admin panel's storage. Longer or frequent ones go on the college's YouTube channel:
a Gallery item in the admin with the YouTube address in Link shows here too (db_content.gallery_videos)."""

VIDEOS = [
    {"yt": "7MxJNXqTZ2Q", "title": "Newman College Kolayam", "cover": "assets/photos/front-gate-900.jpg"},
    {"file": "christmas-2026", "title": "Newman Christmas Celebration 2026", "clubs": ["csm"]},
    {"file": "campus-lights-2026", "title": "Christmas lights on the campus, 2026", "tall": True},
]
