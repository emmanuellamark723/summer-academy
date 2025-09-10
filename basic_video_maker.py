from moviepy.editor import *

# Create a Text Clip
text_clip = TextClip("Hello, World!", fontsize=70, color='white', bg_color='black', size=(640, 360))
text_clip = text_clip.set_duration(5)  # Set duration to 5 seconds

# Add Background Music (Optional)
audio = AudioFileClip("optional")  # Replace with your audio file
text_clip = text_clip.set_audio(audio)

# Export the Video
text_clip.write_videofile("output_video.mp4", fps=24)
