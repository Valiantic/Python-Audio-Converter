import moviepy.editor as mp
import os

def convert_mp4_to_mp3(file_path):
    # Check if file exists
    if not os.path.isfile(file_path):
        print("File not found:", file_path)
        return
    
    # Ensure it's an mp4 file
    if not file_path.lower().endswith(".mp4"):
        print("Please provide an .mp4 file.")
        return
    
    # Load video
    video = mp.VideoFileClip(file_path)
    
    # Extract audio
    audio = video.audio
    
    # Define output path
    output_path = os.path.splitext(file_path)[0] + ".mp3"
    
    # Write audio to mp3
    audio.write_audiofile(output_path)
    
    print("Conversion complete! Saved as:", output_path)

# Example usage:
# Replace with your actual file path
# convert_mp4_to_mp3("C:/Users/Steven/Videos/sample.mp4")
