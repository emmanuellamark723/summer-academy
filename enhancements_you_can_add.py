image_clips = [ImageClip("image1.jpg", duration=2), ImageClip("image2.jpg", duration=2)]
video = concatenate_videoclips(image_clips)
video.write_videofile("slideshow.mp4", fps=24)

