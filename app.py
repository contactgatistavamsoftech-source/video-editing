# # # venv\Scripts\Activate.ps1
# # # final working code  minor problem of space and outline
# # from flask import Flask, render_template, request, jsonify, send_file, url_for
# # import cv2
# # import numpy as np
# # import os
# # from werkzeug.utils import secure_filename
# # import threading
# # import time
# # from pathlib import Path
# # import uuid
# # import secrets
# # from moviepy.editor import VideoFileClip, CompositeVideoClip, ImageClip, ColorClip, AudioFileClip, CompositeAudioClip
# # from PIL import Image, ImageDraw, ImageFont
# # import tempfile
# # import shutil

# # app = Flask(__name__)
# # app.config['SECRET_KEY'] = secrets.token_hex(32)
# # app.config['UPLOAD_FOLDER'] = 'uploads'
# # app.config['OUTPUT_FOLDER'] = 'outputs'
# # app.config['ICON_FOLDER'] = r'C:\Hetvi\video-editing\icons'
# # app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# # app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv', 'webm'}

# # Path(app.config['UPLOAD_FOLDER']).mkdir(parents=True, exist_ok=True)
# # Path(app.config['OUTPUT_FOLDER']).mkdir(parents=True, exist_ok=True)

# # conversion_status = {}

# # class YouTubeShortsConverter:
# #     def __init__(self):
# #         # Load and resize subscribe image
# #         img_path = os.path.join(app.config['ICON_FOLDER'], 'Subscribe.png')
# #         if os.path.exists(img_path):
# #             pil_img = Image.open(img_path)
            
# #             # Size for subscribe button
# #             target_width = 200
# #             original_width, original_height = pil_img.size
# #             new_width = target_width
# #             new_height = int(original_height * (target_width / original_width))
            
# #             pil_img_resized = pil_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
# #             if pil_img_resized.mode == 'RGBA':
# #                 self.img = np.array(pil_img_resized)
# #             else:
# #                 pil_img_rgba = pil_img_resized.convert('RGBA')
# #                 self.img = np.array(pil_img_rgba)
            
# #             print(f"✅ Loaded subscribe image: {new_width}x{new_height}")
# #         else:
# #             self.img = None
# #             print("❌ Subscribe.png not found")
        
# #         # Load LEVEL image
# #         self.level_image_path = os.path.join(app.config['ICON_FOLDER'], 'New LEVEL.png')
# #         if os.path.exists(self.level_image_path):
# #             self.level_pil_img = Image.open(self.level_image_path).convert('RGBA')
# #             print(f"✅ Loaded LEVEL image from: {self.level_image_path}")
# #             print(f"   LEVEL image size: {self.level_pil_img.size}")
# #         else:
# #             self.level_pil_img = None
# #             print(f"❌ LEVEL.png not found at: {self.level_image_path}")
        
# #         # Background music path
# #         self.background_music_path = r'C:\Hetvi\video-editing\music\bgmusic.mp3'
# #         if not os.path.exists(self.background_music_path):
# #             print(f"⚠️ Background music not found at: {self.background_music_path}")
    
# #     def get_edge_colors(self, frame):
# #         """
# #         Extract dominant colors from top and bottom edges of the frame
# #         """
# #         h, w = frame.shape[:2]
        
# #         # Get top edge pixels (first 10 rows)
# #         top_edge = frame[0:10, :]
        
# #         # Get bottom edge pixels (last 10 rows)
# #         bottom_edge = frame[h-10:h, :]
        
# #         # Calculate average colors
# #         top_color = np.mean(top_edge, axis=(0, 1)).astype(int)
# #         bottom_color = np.mean(bottom_edge, axis=(0, 1)).astype(int)
        
# #         # Convert BGR to RGB for moviepy
# #         top_color_rgb = (int(top_color[2]), int(top_color[1]), int(top_color[0]))
# #         bottom_color_rgb = (int(bottom_color[2]), int(bottom_color[1]), int(bottom_color[0]))
        
# #         return top_color_rgb, bottom_color_rgb
    
# #     def seamless_remove_icons(self, frame, icon_positions):
# #         """
# #         Seamlessly remove icons - fill background naturally
# #         Like the icon was never there
# #         """
# #         result = frame.copy()
# #         h, w = frame.shape[:2]
        
# #         # Create a mask for all icon areas to remove
# #         mask = np.zeros((h, w), dtype=np.uint8)
        
# #         for (x, y, icon_w, icon_h) in icon_positions:
# #             # Make sure coordinates are within frame
# #             x = max(0, min(x, w))
# #             y = max(0, min(y, h))
# #             icon_w = min(icon_w, w - x)
# #             icon_h = min(icon_h, h - y)
            
# #             if icon_w > 0 and icon_h > 0:
# #                 # Mark icon area on mask
# #                 mask[y:y+icon_h, x:x+icon_w] = 255
        
# #         # Apply advanced inpainting to fill removed areas naturally
# #         if np.any(mask):
# #             result = cv2.inpaint(result, mask, 8, cv2.INPAINT_NS)
        
# #         return result
    
# #     def detect_icon_positions(self, frame, video_w, video_h):
# #         """
# #         Detect ONLY top-center text (LV:2556)
# #         NO other icons will be removed
# #         """
# #         icon_positions = []
        
# #         # ONLY TOP-CENTER text (LIKE "LV:2556")
# #         icon_positions.append((video_w // 2 - 150, 5, 300, 80))  # Top center text area ONLY
        
# #         return icon_positions
    
# #     def mix_audio_with_background(self, video_audio_path, output_audio_path, task_id):
# #         """
# #         Mix original video audio (100%) with background music (20%)
# #         """
# #         try:
# #             if not os.path.exists(self.background_music_path):
# #                 # No background music, just copy original audio
# #                 if os.path.exists(video_audio_path):
# #                     shutil.copy(video_audio_path, output_audio_path)
# #                 return output_audio_path
            
# #             # Load audio clips
# #             original_audio = AudioFileClip(video_audio_path)
# #             bg_music = AudioFileClip(self.background_music_path)
# #             video_duration = original_audio.duration
            
# #             # Loop background music if it's shorter than video
# #             if bg_music.duration < video_duration:
# #                 loops = int(video_duration / bg_music.duration) + 1
# #                 bg_music_looped = bg_music
# #                 for _ in range(loops - 1):
# #                     bg_music_looped = bg_music_looped + bg_music
# #                 bg_music = bg_music_looped
            
# #             # Trim background music to match video duration
# #             bg_music = bg_music.subclip(0, video_duration)
            
# #             # Adjust volumes: original 100% (volume=1), background 20% (volume=0.2)
# #             original_audio = original_audio.volumex(1.0)
# #             bg_music = bg_music.volumex(0.2)
            
# #             # Mix audio tracks
# #             mixed_audio = CompositeAudioClip([original_audio, bg_music])
            
# #             # Write mixed audio to file
# #             mixed_audio.write_audiofile(
# #                 output_audio_path,
# #                 fps=44100,
# #                 nbytes=2,
# #                 verbose=False,
# #                 logger=None
# #             )
            
# #             original_audio.close()
# #             bg_music.close()
# #             mixed_audio.close()
            
# #             print("✅ Audio mixed: Original 100%, Background 20%")
# #             return output_audio_path
            
# #         except Exception as e:
# #             print(f"Error mixing audio: {e}")
# #             if os.path.exists(video_audio_path):
# #                 shutil.copy(video_audio_path, output_audio_path)
# #             return output_audio_path
    
# #     def extract_audio_from_video(self, video_path, audio_output_path):
# #         """
# #         Extract audio from video file using moviepy
# #         """
# #         try:
# #             video = VideoFileClip(video_path)
# #             if video.audio is not None:
# #                 video.audio.write_audiofile(
# #                     audio_output_path,
# #                     fps=44100,
# #                     nbytes=2,
# #                     verbose=False,
# #                     logger=None
# #                 )
# #                 video.close()
# #                 return True
# #             video.close()
# #             return False
# #         except Exception as e:
# #             print(f"Error extracting audio: {e}")
# #             return False
    
# #     def center_video_with_color_fill(self, input_path, output_path, task_id):
# #         """
# #         Center the video vertically and fill top/bottom with matching colors
# #         """
# #         try:
# #             # Open video with moviepy
# #             video = VideoFileClip(input_path)
# #             original_w = video.w
# #             original_h = video.h
            
# #             # Target size for YouTube Shorts (9:16 aspect ratio)
# #             target_w = 1080
# #             target_h = 1920
            
# #             # Calculate scaling to fit within target dimensions while maintaining aspect ratio
# #             scale = min(target_w / original_w, target_h / original_h)
# #             new_w = int(original_w * scale)
# #             new_h = int(original_h * scale)
            
# #             # Resize video
# #             resized_video = video.resize((new_w, new_h))
            
# #             # Get first frame to extract edge colors
# #             first_frame = resized_video.get_frame(0)
            
# #             # Convert frame to BGR for OpenCV processing
# #             frame_bgr = cv2.cvtColor(first_frame, cv2.COLOR_RGB2BGR)
            
# #             # Get top and bottom edge colors
# #             top_color_rgb, bottom_color_rgb = self.get_edge_colors(frame_bgr)
            
# #             print(f"Top edge color: {top_color_rgb}")
# #             print(f"Bottom edge color: {bottom_color_rgb}")
            
# #             # Create colored backgrounds
# #             # Calculate vertical padding
# #             vertical_padding = target_h - new_h
# #             top_padding = vertical_padding // 2
# #             bottom_padding = vertical_padding - top_padding
            
# #             # Top background (matches top edge color)
# #             if top_padding > 0:
# #                 top_bg = ColorClip(size=(target_w, top_padding), color=top_color_rgb)
# #                 top_bg = top_bg.set_duration(video.duration)
# #             else:
# #                 top_bg = None
            
# #             # Bottom background (matches bottom edge color)
# #             if bottom_padding > 0:
# #                 bottom_bg = ColorClip(size=(target_w, bottom_padding), color=bottom_color_rgb)
# #                 bottom_bg = bottom_bg.set_duration(video.duration)
# #             else:
# #                 bottom_bg = None
            
# #             # Position the resized video in center
# #             video_x = (target_w - new_w) // 2
# #             video_y = top_padding
# #             positioned_video = resized_video.set_position((video_x, video_y))
            
# #             # Create composite
# #             clips_to_composite = [positioned_video]
# #             if top_bg:
# #                 top_bg = top_bg.set_position((0, 0))
# #                 clips_to_composite.append(top_bg)
# #             if bottom_bg:
# #                 bottom_bg = bottom_bg.set_position((0, target_h - bottom_padding))
# #                 clips_to_composite.append(bottom_bg)
            
# #             # Create final composite
# #             final = CompositeVideoClip(clips_to_composite, size=(target_w, target_h))
            
# #             # Keep original audio
# #             if video.audio is not None:
# #                 final = final.set_audio(video.audio)
            
# #             # Write final video
# #             conversion_status[task_id]['status_message'] = 'Centering video and applying color fill...'
            
# #             final.write_videofile(
# #                 output_path,
# #                 codec='libx264',
# #                 audio_codec='aac',
# #                 fps=video.fps,
# #                 preset='medium',
# #                 threads=4,
# #                 logger=None,
# #                 verbose=False
# #             )
            
# #             video.close()
# #             final.close()
            
# #             return True
            
# #         except Exception as e:
# #             print(f"Error in centering video: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             return False
    
# #     def process_video_remove_icons(self, input_path, task_id):
# #         """
# #         Process video to seamlessly remove ONLY top-center text
# #         """
# #         try:
# #             # Open video
# #             cap = cv2.VideoCapture(input_path)
            
# #             # Get video properties
# #             fps = int(cap.get(cv2.CAP_PROP_FPS))
# #             width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# #             height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# #             total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
# #             print(f"Total frames to process: {total_frames}")
# #             print(f"Video size: {width}x{height}")
            
# #             # Define codec and create VideoWriter
# #             fourcc = cv2.VideoWriter_fourcc(*'mp4v')
# #             temp_output = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
# #             temp_path = temp_output.name
# #             temp_output.close()
            
# #             out = cv2.VideoWriter(temp_path, fourcc, fps, (width, height))
            
# #             # Detect icon positions using first frame
# #             ret, first_frame = cap.read()
# #             if ret:
# #                 icon_positions = self.detect_icon_positions(first_frame, width, height)
# #                 print(f"Will remove icons from {len(icon_positions)} position (TOP-CENTER ONLY)")
# #                 for i, pos in enumerate(icon_positions):
# #                     print(f"  Position {i+1}: {pos}")
# #                 cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            
# #             frame_count = 0
# #             last_progress = 0
            
# #             while True:
# #                 ret, frame = cap.read()
# #                 if not ret:
# #                     break
                
# #                 # Calculate and update progress
# #                 frame_count += 1
# #                 progress = int((frame_count / total_frames) * 100)
                
# #                 # Update progress every 1%
# #                 if progress != last_progress:
# #                     last_progress = progress
# #                     conversion_status[task_id]['progress'] = progress
# #                     conversion_status[task_id]['status_message'] = f'Removing top-center text... {progress}%'
# #                     print(f"Progress: {progress}% - Frame {frame_count}/{total_frames}")
                
# #                 # Seamlessly remove ONLY top-center text
# #                 cleaned_frame = self.seamless_remove_icons(frame, icon_positions)
                
# #                 # Write frame
# #                 out.write(cleaned_frame)
            
# #             # Release everything
# #             cap.release()
# #             out.release()
            
# #             print(f"✅ Processed {frame_count} frames - Top-center text removed seamlessly")
# #             return temp_path
            
# #         except Exception as e:
# #             print(f"Error in icon removal: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             return None
    
# #     def add_audio_to_video(self, video_path, audio_path, output_path):
# #         """
# #         Add mixed audio to video using moviepy
# #         """
# #         try:
# #             video = VideoFileClip(video_path)
# #             audio = AudioFileClip(audio_path)
            
# #             final_video = video.set_audio(audio)
            
# #             final_video.write_videofile(
# #                 output_path,
# #                 codec='libx264',
# #                 audio_codec='aac',
# #                 fps=video.fps,
# #                 preset='medium',
# #                 threads=4,
# #                 logger=None,
# #                 verbose=False
# #             )
            
# #             video.close()
# #             audio.close()
# #             final_video.close()
            
# #             return True
            
# #         except Exception as e:
# #             print(f"Error adding audio: {e}")
# #             shutil.copy(video_path, output_path)
# #             return False
    
# #     def add_subscribe_at_end(self, video_path, output_path, task_id):
# #         """
# #         Add subscribe image ONLY at the very end of video
# #         """
# #         try:
# #             conversion_status[task_id]['status_message'] = 'Adding subscribe button at end...'
# #             conversion_status[task_id]['progress'] = 0
            
# #             # Load the processed video
# #             video = VideoFileClip(video_path)
# #             dur = video.duration
# #             fps = video.fps
# #             w, h = video.w, video.h
            
# #             print(f"Adding subscribe overlay to {w}x{h} video")
# #             print(f"Video duration: {dur} seconds")
            
# #             # Create clips list
# #             clips = [video]
            
# #             # Add subscribe image at bottom center ONLY at the end
# #             if self.img is not None:
# #                 img_h, img_w = self.img.shape[:2]
                
# #                 # Calculate position (bottom center)
# #                 x = (w - img_w) // 2
# #                 y = h - img_h - 30
                
# #                 print(f"Subscribe image at bottom center: ({x}, {y}), Size: {img_w}x{img_h}")
# #                 print(f"Subscribe will appear in last 3 seconds (from {dur-3} to {dur})")
                
# #                 # Create image clip that appears in last 3 seconds
# #                 img_clip = ImageClip(self.img, transparent=True, duration=3.0)
# #                 img_clip = img_clip.set_position((x, y))
# #                 # Start in last 3 seconds of video
# #                 img_clip = img_clip.set_start(max(0, dur - 3))
# #                 clips.append(img_clip)
            
# #             # Composite everything
# #             final = CompositeVideoClip(clips, size=(w, h))
            
# #             # Keep original audio (already mixed)
# #             if video.audio is not None:
# #                 final = final.set_audio(video.audio)
            
# #             # Write final video
# #             conversion_status[task_id]['status_message'] = 'Rendering final video...'
            
# #             final.write_videofile(
# #                 output_path,
# #                 codec='libx264',
# #                 audio_codec='aac',
# #                 fps=fps,
# #                 preset='medium',
# #                 threads=4,
# #                 logger=None,
# #                 verbose=False
# #             )
            
# #             conversion_status[task_id]['progress'] = 100
            
# #             video.close()
# #             final.close()
            
# #             return True
            
# #         except Exception as e:
# #             print(f"Error adding subscribe overlay: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             return False
    
# #     def add_level_overlay(self, video_path, output_path, task_id, level_number):
# #         """
# #         Add LEVEL image with "LEVEL" text + dynamic number
# #         SAME COLOR (white) for both texts with MORE SPACE around for natural look
# #         """
# #         try:
# #             print(f"\n{'='*50}")
# #             print(f"STARTING LEVEL OVERLAY - Level Number: {level_number}")
# #             print(f"{'='*50}")
            
# #             conversion_status[task_id]['status_message'] = f'Adding LEVEL {level_number} overlay at top center...'
            
# #             # Load the video
# #             video = VideoFileClip(video_path)
# #             dur = video.duration
# #             w, h = video.w, video.h
            
# #             print(f"Video size: {w}x{h}")
            
# #             if self.level_pil_img is None:
# #                 print("❌ LEVEL image not available")
# #                 shutil.copy(video_path, output_path)
# #                 video.close()
# #                 return True
            
# #             # Create a copy of the LEVEL image (this is the background image)
# #             level_img = self.level_pil_img.copy()
# #             original_img_width, original_img_height = level_img.size
# #             print(f"Original LEVEL image size: {original_img_width}x{original_img_height}")
            
# #             # Convert level number to string
# #             number_text = str(level_number)
            
# #             # Target size for the LEVEL image on video - LARGER for better visibility
# #             target_width = 450  # Increased from 400 for more space
# #             target_height = int((target_width / original_img_width) * original_img_height)
            
# #             # Resize the image to target size
# #             level_img_resized = level_img.resize((target_width, target_height), Image.Resampling.LANCZOS)
# #             print(f"Resized LEVEL image to: {target_width}x{target_height}")
            
# #             # Create drawing context
# #             draw = ImageDraw.Draw(level_img_resized)
            
# #             # Define the two text parts
# #             level_text = "LEVEL"
            
# #             # INCREASED PADDING for more natural look (35% total padding = 17.5% on each side)
# #             padding_percent = 0.35  # 35% total padding (more breathing room)
# #             max_text_width = target_width * (1 - padding_percent)
# #             max_text_height = target_height * (1 - padding_percent)
            
# #             print(f"Max text area: {max_text_width:.0f}x{max_text_height:.0f} (with {padding_percent*100}% total padding)")
            
# #             # Find optimal font size that fits the combined text "LEVEL 298"
# #             combined_text = f"{level_text} {number_text}"
# #             optimal_font_size = self.find_perfect_font_size(combined_text, max_text_width, max_text_height)
# #             print(f"Optimal font size for combined text: {optimal_font_size}px")
            
# #             # Load font (BOLD for better visibility)
# #             font = self.load_bold_font(optimal_font_size)
            
# #             # Get dimensions of full text
# #             bbox_full = draw.textbbox((0, 0), combined_text, font=font)
# #             full_text_width = bbox_full[2] - bbox_full[0]
# #             full_text_height = bbox_full[3] - bbox_full[1]
            
# #             # Calculate PERFECT CENTER position for the full text
# #             center_x = target_width // 2
# #             center_y = target_height // 2
# #             full_text_x = center_x - (full_text_width // 2)
# #             full_text_y = center_y - (full_text_height // 2)
            
# #             print(f"Full text size: {full_text_width}x{full_text_height}")
# #             print(f"Full text position (centered): ({full_text_x}, {full_text_y})")
            
# #             # Calculate padding (for verification)
# #             left_padding = full_text_x
# #             right_padding = target_width - (full_text_x + full_text_width)
# #             top_padding = full_text_y
# #             bottom_padding = target_height - (full_text_y + full_text_height)
            
# #             print(f"Padding - Left: {left_padding}, Right: {right_padding}, Top: {top_padding}, Bottom: {bottom_padding}")
            
# #             # SAME COLOR for both texts (White)
# #             outline_color = (0, 0, 0)  # Black outline
# #             text_color = (255, 255, 255)  # White for BOTH "LEVEL" and number
            
# #             # Get position for "LEVEL" text
# #             bbox_level = draw.textbbox((0, 0), level_text, font=font)
# #             level_width = bbox_level[2] - bbox_level[0]
            
# #             # Position "LEVEL" text at the same Y, but starting from full_text_x
# #             level_x = full_text_x
# #             level_y = full_text_y
            
# #             # Position number text right after "LEVEL " (with a space)
# #             space_width = draw.textlength(" ", font=font)
# #             number_x = full_text_x + level_width + space_width
# #             number_y = full_text_y
            
# #             print(f"'LEVEL' position: ({level_x}, {level_y})")
# #             print(f"Number position: ({number_x}, {number_y})")
            
# #             # Draw outline for "LEVEL" (thicker outline for better visibility)
# #             for offset_x, offset_y in [(-2,-2), (-2,0), (-2,2), (0,-2), (0,2), (2,-2), (2,0), (2,2)]:
# #                 draw.text((level_x + offset_x, level_y + offset_y), level_text, fill=outline_color, font=font)
            
# #             # Draw "LEVEL" text (White)
# #             draw.text((level_x, level_y), level_text, fill=text_color, font=font)
            
# #             # Draw outline for number
# #             for offset_x, offset_y in [(-2,-2), (-2,0), (-2,2), (0,-2), (0,2), (2,-2), (2,0), (2,2)]:
# #                 draw.text((number_x + offset_x, number_y + offset_y), number_text, fill=outline_color, font=font)
            
# #             # Draw number text (White - same color as LEVEL)
# #             draw.text((number_x, number_y), number_text, fill=text_color, font=font)
            
# #             print(f"✅ 'LEVEL {number_text}' drawn with SAME WHITE COLOR and EXTRA SPACE for natural look!")
            
# #             # Convert to numpy array
# #             level_img_np = np.array(level_img_resized)
            
# #             # Position at top center of video
# #             x_position = (w - target_width) // 2
# #             y_position = 40  # Slightly lower from top (40px instead of 30)
            
# #             print(f"Image position on video: ({x_position}, {y_position})")
            
# #             # Create image clip for entire video duration
# #             level_clip = ImageClip(level_img_np, transparent=True, duration=dur)
# #             level_clip = level_clip.set_position((x_position, y_position))
            
# #             # Composite
# #             final = CompositeVideoClip([video, level_clip], size=(w, h))
            
# #             # Keep audio
# #             if video.audio is not None:
# #                 final = final.set_audio(video.audio)
            
# #             # Write video
# #             conversion_status[task_id]['status_message'] = f'Rendering video with LEVEL {level_number} overlay...'
            
# #             final.write_videofile(
# #                 output_path,
# #                 codec='libx264',
# #                 audio_codec='aac',
# #                 fps=video.fps,
# #                 preset='medium',
# #                 threads=4,
# #                 logger=None,
# #                 verbose=False
# #             )
            
# #             video.close()
# #             final.close()
            
# #             print(f"✅ LEVEL {level_number} overlay added - Text PERFECTLY CENTERED with MORE SPACE!")
# #             print(f"{'='*50}\n")
# #             return True
            
# #         except Exception as e:
# #             print(f"❌ Error adding LEVEL overlay: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             shutil.copy(video_path, output_path)
# #             return False
    
# #     def find_perfect_font_size(self, text, max_width, max_height):
# #         """
# #         Find the largest font size that fits PERFECTLY within the given dimensions
# #         """
# #         # Try common font paths
# #         font_path = None
# #         for path in ["C:\\Windows\\Fonts\\arialbd.ttf", "C:\\Windows\\Fonts\\arial.ttf", "C:\\Windows\\Fonts\\segoeuib.ttf"]:
# #             if os.path.exists(path):
# #                 font_path = path
# #                 break
        
# #         # Binary search for optimal font size
# #         low, high = 10, 250
# #         best_size = 10
        
# #         while low <= high:
# #             mid = (low + high) // 2
# #             try:
# #                 if font_path:
# #                     font = ImageFont.truetype(font_path, mid)
# #                 else:
# #                     font = ImageFont.load_default()
                
# #                 # Measure text
# #                 temp_img = Image.new('RGBA', (1, 1))
# #                 temp_draw = ImageDraw.Draw(temp_img)
# #                 bbox = temp_draw.textbbox((0, 0), text, font=font)
# #                 text_width = bbox[2] - bbox[0]
# #                 text_height = bbox[3] - bbox[1]
                
# #                 # Check if text fits within max dimensions
# #                 if text_width <= max_width and text_height <= max_height:
# #                     best_size = mid
# #                     low = mid + 1
# #                 else:
# #                     high = mid - 1
# #             except:
# #                 high = mid - 1
        
# #         return max(20, best_size)
    
# #     def load_bold_font(self, font_size):
# #         """
# #         Load a BOLD font for better visibility
# #         """
# #         try:
# #             # Prefer bold fonts first
# #             font_paths = [
# #                 "C:\\Windows\\Fonts\\arialbd.ttf",  # Arial Bold
# #                 "C:\\Windows\\Fonts\\segoeuib.ttf",  # Segoe UI Bold
# #                 "C:\\Windows\\Fonts\\consolab.ttf",  # Consolas Bold
# #                 "C:\\Windows\\Fonts\\arial.ttf",  # Arial Regular (fallback)
# #                 "C:\\Windows\\Fonts\\segoeui.ttf"  # Segoe UI Regular (fallback)
# #             ]
# #             for font_path in font_paths:
# #                 if os.path.exists(font_path):
# #                     font = ImageFont.truetype(font_path, font_size)
# #                     print(f"✅ Loaded BOLD font from: {font_path} (size: {font_size})")
# #                     return font
            
# #             print(f"⚠️ Using default font (size: {font_size})")
# #             return ImageFont.load_default()
# #         except Exception as e:
# #             print(f"⚠️ Font error: {e}, using default")
# #             return ImageFont.load_default()
    
# #     def load_font(self, font_size):
# #         """
# #         Load a font with the specified size (kept for compatibility)
# #         """
# #         return self.load_bold_font(font_size)
    
# #     def find_optimal_font_size(self, text, max_width, max_height):
# #         """Legacy method - kept for compatibility"""
# #         return self.find_perfect_font_size(text, max_width, max_height)
    
# #     def convert(self, input_path, output_path, task_id, level_number=298):
# #         try:
# #             conversion_status[task_id] = {
# #                 'status': 'processing', 
# #                 'progress': 0, 
# #                 'status_message': 'Starting video conversion...'
# #             }
            
# #             # Step 1: Extract original audio from video
# #             conversion_status[task_id]['status_message'] = 'Extracting audio...'
# #             conversion_status[task_id]['progress'] = 5
            
# #             temp_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix='.wav').name
# #             self.extract_audio_from_video(input_path, temp_audio_path)
            
# #             # Step 2: Mix audio with background music
# #             conversion_status[task_id]['status_message'] = 'Mixing audio with background music...'
# #             conversion_status[task_id]['progress'] = 10
            
# #             mixed_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix='.wav').name
# #             self.mix_audio_with_background(temp_audio_path, mixed_audio_path, task_id)
            
# #             # Step 3: Remove top-center text
# #             conversion_status[task_id]['status_message'] = 'Removing top-center text...'
# #             conversion_status[task_id]['progress'] = 15
            
# #             cleaned_video_path = self.process_video_remove_icons(input_path, task_id)
            
# #             if cleaned_video_path is None:
# #                 raise Exception("Failed to remove text")
            
# #             # Step 4: Center video with color fill
# #             conversion_status[task_id]['status_message'] = 'Centering video and filling colors...'
# #             conversion_status[task_id]['progress'] = 60
            
# #             centered_video_path = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
# #             success_center = self.center_video_with_color_fill(cleaned_video_path, centered_video_path, task_id)
            
# #             if not success_center:
# #                 raise Exception("Failed to center video")
            
# #             # Clean up temp file from step 3
# #             if os.path.exists(cleaned_video_path):
# #                 try:
# #                     os.remove(cleaned_video_path)
# #                     print("Cleaned up temporary file from text removal")
# #                 except:
# #                     pass
            
# #             # Step 5: Add mixed audio to video
# #             conversion_status[task_id]['status_message'] = 'Adding mixed audio to video...'
# #             conversion_status[task_id]['progress'] = 80
            
# #             temp_video_with_audio = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
# #             self.add_audio_to_video(centered_video_path, mixed_audio_path, temp_video_with_audio)
            
# #             # Clean up centered video temp file
# #             if os.path.exists(centered_video_path):
# #                 try:
# #                     os.remove(centered_video_path)
# #                     print("Cleaned up centered video file")
# #                 except:
# #                     pass
            
# #             # Step 6: Add LEVEL overlay
# #             conversion_status[task_id]['status_message'] = f'Adding LEVEL {level_number} overlay...'
# #             conversion_status[task_id]['progress'] = 85
            
# #             temp_video_with_level = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
# #             success_level = self.add_level_overlay(temp_video_with_audio, temp_video_with_level, task_id, level_number)
            
# #             # Clean up temp video with audio
# #             if os.path.exists(temp_video_with_audio):
# #                 try:
# #                     os.remove(temp_video_with_audio)
# #                 except:
# #                     pass
            
# #             if not success_level:
# #                 temp_video_with_level = temp_video_with_audio
# #                 print("⚠️ LEVEL overlay failed, continuing without it")
            
# #             # Step 7: Add subscribe image at the end
# #             success = self.add_subscribe_at_end(temp_video_with_level, output_path, task_id)
            
# #             # Clean up temp video with level
# #             if temp_video_with_level != temp_video_with_audio and os.path.exists(temp_video_with_level):
# #                 try:
# #                     os.remove(temp_video_with_level)
# #                 except:
# #                     pass
            
# #             # Clean up audio temp files
# #             for temp_file in [temp_audio_path, mixed_audio_path]:
# #                 if os.path.exists(temp_file):
# #                     try:
# #                         os.remove(temp_file)
# #                     except:
# #                         pass
            
# #             if success:
# #                 conversion_status[task_id] = {
# #                     'status': 'completed', 
# #                     'progress': 100,
# #                     'output_path': output_path,
# #                     'status_message': f'Complete! LEVEL {level_number} added at top center!'
# #                 }
# #                 print(f"✅ Done - LEVEL {level_number} added successfully!")
# #                 return True
# #             else:
# #                 raise Exception("Failed to add subscribe overlay")
            
# #         except Exception as e:
# #             conversion_status[task_id] = {
# #                 'status': 'failed', 
# #                 'error': str(e),
# #                 'status_message': f'Error: {str(e)}'
# #             }
# #             print(f"Error: {e}")
# #             import traceback
# #             traceback.print_exc()
# #             return False

# # # Routes
# # def allowed_file(f):
# #     return '.' in f and f.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# # @app.route('/')
# # def index():
# #     return render_template('index.html')

# # @app.route('/upload', methods=['POST'])
# # def upload():
# #     if 'video' not in request.files:
# #         return jsonify({'error': 'No video'}), 400
    
# #     file = request.files['video']
# #     if file.filename == '':
# #         return jsonify({'error': 'No file'}), 400
    
# #     if not allowed_file(file.filename):
# #         return jsonify({'error': 'Invalid type'}), 400
    
# #     # Get level number from form data
# #     level_number = request.form.get('level_number', 298)
# #     try:
# #         level_number = int(level_number)
# #     except:
# #         level_number = 298
    
# #     print(f"📝 Received level number: {level_number}")
    
# #     task_id = str(uuid.uuid4())
# #     fname = secure_filename(f"{task_id}_{file.filename}")
# #     in_path = os.path.join(app.config['UPLOAD_FOLDER'], fname)
# #     file.save(in_path)
    
# #     out_path = os.path.join(app.config['OUTPUT_FOLDER'], f"{task_id}_output.mp4")
    
# #     converter = YouTubeShortsConverter()
# #     thread = threading.Thread(target=converter.convert, args=(in_path, out_path, task_id, level_number))
# #     thread.daemon = True
# #     thread.start()
    
# #     return jsonify({'task_id': task_id})

# # @app.route('/status/<task_id>')
# # def status(task_id):
# #     return jsonify(conversion_status.get(task_id, {'error': 'not found'}))

# # @app.route('/download/<task_id>')
# # def download(task_id):
# #     s = conversion_status.get(task_id)
# #     if not s or s['status'] != 'completed':
# #         return jsonify({'error': 'not ready'}), 400
# #     return send_file(s['output_path'], as_attachment=True)

# # @app.route('/preview/<task_id>')
# # def preview(task_id):
# #     s = conversion_status.get(task_id)
# #     if not s or s['status'] != 'completed':
# #         return jsonify({'error': 'not ready'}), 400
# #     return send_file(s['output_path'], mimetype='video/mp4')

# # if __name__ == '__main__':
# #     app.run(debug=True, host='0.0.0.0', port=5000)











# #NO BACKGROUND MUSIC
# from flask import Flask, render_template, request, jsonify, send_file, url_for
# import cv2
# import numpy as np
# import os
# from werkzeug.utils import secure_filename
# import threading
# import time
# from pathlib import Path
# import uuid
# import secrets
# from moviepy.editor import VideoFileClip, CompositeVideoClip, ImageClip, ColorClip, AudioFileClip, CompositeAudioClip
# from PIL import Image, ImageDraw, ImageFont
# import tempfile
# import shutil

# app = Flask(__name__)
# app.config['SECRET_KEY'] = secrets.token_hex(32)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['ICON_FOLDER'] = r'C:\Hetvi\video-editing\icons'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv', 'webm'}
# app.config['TARGET_DURATION'] = 20  # Target duration in seconds

# Path(app.config['UPLOAD_FOLDER']).mkdir(parents=True, exist_ok=True)
# Path(app.config['OUTPUT_FOLDER']).mkdir(parents=True, exist_ok=True)

# conversion_status = {}

# class YouTubeShortsConverter:
#     def __init__(self):
#         # Load and resize subscribe image
#         img_path = os.path.join(app.config['ICON_FOLDER'], 'Subscribe.png')
#         if os.path.exists(img_path):
#             pil_img = Image.open(img_path)
            
#             # Size for subscribe button
#             target_width = 200
#             original_width, original_height = pil_img.size
#             new_width = target_width
#             new_height = int(original_height * (target_width / original_width))
            
#             pil_img_resized = pil_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
#             if pil_img_resized.mode == 'RGBA':
#                 self.img = np.array(pil_img_resized)
#             else:
#                 pil_img_rgba = pil_img_resized.convert('RGBA')
#                 self.img = np.array(pil_img_rgba)
            
#             print(f"✅ Loaded subscribe image: {new_width}x{new_height}")
#         else:
#             self.img = None
#             print("❌ Subscribe.png not found")
        
#         # Load LEVEL image
#         self.level_image_path = os.path.join(app.config['ICON_FOLDER'], 'New LEVEL.png')
#         if os.path.exists(self.level_image_path):
#             self.level_pil_img = Image.open(self.level_image_path).convert('RGBA')
#             print(f"✅ Loaded LEVEL image from: {self.level_image_path}")
#             print(f"   LEVEL image size: {self.level_pil_img.size}")
#         else:
#             self.level_pil_img = None
#             print(f"❌ LEVEL.png not found at: {self.level_image_path}")
        
#         # Background music path
#         self.background_music_path = r'C:\Hetvi\video-editing\music\bgmusic.mp3'
#         if not os.path.exists(self.background_music_path):
#             print(f"⚠️ Background music not found at: {self.background_music_path}")
    
#     def adjust_video_speed(self, input_path, output_path, task_id):
#         """
#         Adjust video speed to make it exactly 20 seconds if longer
#         """
#         try:
#             video = VideoFileClip(input_path)
#             original_duration = video.duration
#             target_duration = app.config['TARGET_DURATION']
            
#             print(f"Original video duration: {original_duration:.2f} seconds")
#             print(f"Target duration: {target_duration} seconds")
            
#             if original_duration > target_duration:
#                 speed_factor = original_duration / target_duration
#                 print(f"Video needs to be sped up by {speed_factor:.2f}x")
                
#                 if speed_factor > 5:
#                     speed_factor = 5
#                     print(f"⚠️ Limiting speed to 5x")
                
#                 sped_up_video = video.speedx(factor=speed_factor)
                
#                 sped_up_video.write_videofile(
#                     output_path,
#                     codec='libx264',
#                     audio_codec='aac',
#                     fps=video.fps,
#                     preset='medium',
#                     threads=4,
#                     logger=None,
#                     verbose=False
#                 )
                
#                 video.close()
#                 sped_up_video.close()
                
#                 return True, speed_factor
#             else:
#                 print(f"Video is already {original_duration:.2f} seconds (≤ {target_duration} seconds)")
#                 shutil.copy(input_path, output_path)
#                 video.close()
#                 return True, 1.0
                
#         except Exception as e:
#             print(f"Error adjusting video speed: {e}")
#             return False, 1.0
    
#     def get_edge_colors(self, frame):
#         """
#         Extract dominant colors from top and bottom edges of the frame
#         """
#         h, w = frame.shape[:2]
        
#         top_edge = frame[0:10, :]
#         bottom_edge = frame[h-10:h, :]
        
#         top_color = np.mean(top_edge, axis=(0, 1)).astype(int)
#         bottom_color = np.mean(bottom_edge, axis=(0, 1)).astype(int)
        
#         top_color_rgb = (int(top_color[2]), int(top_color[1]), int(top_color[0]))
#         bottom_color_rgb = (int(bottom_color[2]), int(bottom_color[1]), int(bottom_color[0]))
        
#         return top_color_rgb, bottom_color_rgb
    
#     def seamless_remove_icons(self, frame, icon_positions):
#         """
#         Seamlessly remove icons - fill background naturally
#         """
#         result = frame.copy()
#         h, w = frame.shape[:2]
        
#         mask = np.zeros((h, w), dtype=np.uint8)
        
#         for (x, y, icon_w, icon_h) in icon_positions:
#             x = max(0, min(x, w))
#             y = max(0, min(y, h))
#             icon_w = min(icon_w, w - x)
#             icon_h = min(icon_h, h - y)
            
#             if icon_w > 0 and icon_h > 0:
#                 mask[y:y+icon_h, x:x+icon_w] = 255
        
#         if np.any(mask):
#             result = cv2.inpaint(result, mask, 8, cv2.INPAINT_NS)
        
#         return result
    
#     def detect_icon_positions(self, frame, video_w, video_h):
#         """
#         Detect ONLY top-center text (LV:2556)
#         """
#         icon_positions = []
#         icon_positions.append((video_w // 2 - 150, 5, 300, 80))
#         return icon_positions
    
#     def mix_audio_with_background(self, video_audio_path, output_audio_path, task_id, speed_factor=1.0):
#         """
#         Mix original video audio (100%) with background music (20%)
#         """
#         try:
#             if not os.path.exists(self.background_music_path):
#                 if os.path.exists(video_audio_path):
#                     shutil.copy(video_audio_path, output_audio_path)
#                 return output_audio_path
            
#             original_audio = AudioFileClip(video_audio_path)
#             bg_music = AudioFileClip(self.background_music_path)
#             video_duration = original_audio.duration / speed_factor
            
#             print(f"Original audio duration: {original_audio.duration:.2f}")
#             print(f"Adjusted audio duration: {video_duration:.2f}")
            
#             if bg_music.duration < video_duration:
#                 loops = int(video_duration / bg_music.duration) + 1
#                 bg_music_looped = bg_music
#                 for _ in range(loops - 1):
#                     bg_music_looped = bg_music_looped + bg_music
#                 bg_music = bg_music_looped
            
#             bg_music = bg_music.subclip(0, video_duration)
            
#             if speed_factor != 1.0:
#                 original_audio = original_audio.speedx(factor=speed_factor)
#                 print(f"Sped up original audio by {speed_factor:.2f}x")
            
#             # Original audio 100%, Background music 20%
#             original_audio = original_audio.volumex(1.0)
#             bg_music = bg_music.volumex(0.2)
            
#             mixed_audio = CompositeAudioClip([original_audio, bg_music])
            
#             mixed_audio.write_audiofile(
#                 output_audio_path,
#                 fps=44100,
#                 nbytes=2,
#                 verbose=False,
#                 logger=None
#             )
            
#             original_audio.close()
#             bg_music.close()
#             mixed_audio.close()
            
#             print(f"✅ Audio mixed: Original 100%, Background 20% (Speed factor: {speed_factor}x)")
#             return output_audio_path
            
#         except Exception as e:
#             print(f"Error mixing audio: {e}")
#             if os.path.exists(video_audio_path):
#                 shutil.copy(video_audio_path, output_audio_path)
#             return output_audio_path
    
#     def extract_audio_from_video(self, video_path, audio_output_path):
#         """
#         Extract audio from video file
#         """
#         try:
#             video = VideoFileClip(video_path)
#             if video.audio is not None:
#                 video.audio.write_audiofile(
#                     audio_output_path,
#                     fps=44100,
#                     nbytes=2,
#                     verbose=False,
#                     logger=None
#                 )
#                 video.close()
#                 return True
#             video.close()
#             return False
#         except Exception as e:
#             print(f"Error extracting audio: {e}")
#             return False
    
#     def center_video_with_color_fill(self, input_path, output_path, task_id):
#         """
#         Center the video vertically and fill top/bottom with matching colors
#         """
#         try:
#             video = VideoFileClip(input_path)
#             original_w = video.w
#             original_h = video.h
            
#             target_w = 1080
#             target_h = 1920
            
#             scale = min(target_w / original_w, target_h / original_h)
#             new_w = int(original_w * scale)
#             new_h = int(original_h * scale)
            
#             resized_video = video.resize((new_w, new_h))
            
#             first_frame = resized_video.get_frame(0)
#             frame_bgr = cv2.cvtColor(first_frame, cv2.COLOR_RGB2BGR)
#             top_color_rgb, bottom_color_rgb = self.get_edge_colors(frame_bgr)
            
#             print(f"Top edge color: {top_color_rgb}")
#             print(f"Bottom edge color: {bottom_color_rgb}")
            
#             vertical_padding = target_h - new_h
#             top_padding = vertical_padding // 2
#             bottom_padding = vertical_padding - top_padding
            
#             if top_padding > 0:
#                 top_bg = ColorClip(size=(target_w, top_padding), color=top_color_rgb)
#                 top_bg = top_bg.set_duration(video.duration)
#             else:
#                 top_bg = None
            
#             if bottom_padding > 0:
#                 bottom_bg = ColorClip(size=(target_w, bottom_padding), color=bottom_color_rgb)
#                 bottom_bg = bottom_bg.set_duration(video.duration)
#             else:
#                 bottom_bg = None
            
#             video_x = (target_w - new_w) // 2
#             video_y = top_padding
#             positioned_video = resized_video.set_position((video_x, video_y))
            
#             clips_to_composite = [positioned_video]
#             if top_bg:
#                 top_bg = top_bg.set_position((0, 0))
#                 clips_to_composite.append(top_bg)
#             if bottom_bg:
#                 bottom_bg = bottom_bg.set_position((0, target_h - bottom_padding))
#                 clips_to_composite.append(bottom_bg)
            
#             final = CompositeVideoClip(clips_to_composite, size=(target_w, target_h))
            
#             if video.audio is not None:
#                 final = final.set_audio(video.audio)
            
#             conversion_status[task_id]['status_message'] = 'Centering video and applying color fill...'
            
#             final.write_videofile(
#                 output_path,
#                 codec='libx264',
#                 audio_codec='aac',
#                 fps=video.fps,
#                 preset='medium',
#                 threads=4,
#                 logger=None,
#                 verbose=False
#             )
            
#             video.close()
#             final.close()
            
#             return True
            
#         except Exception as e:
#             print(f"Error in centering video: {e}")
#             return False
    
#     def process_video_remove_icons(self, input_path, task_id):
#         """
#         Process video to seamlessly remove ONLY top-center text
#         """
#         try:
#             cap = cv2.VideoCapture(input_path)
            
#             fps = int(cap.get(cv2.CAP_PROP_FPS))
#             width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#             height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#             total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
#             print(f"Total frames to process: {total_frames}")
#             print(f"Video size: {width}x{height}")
            
#             fourcc = cv2.VideoWriter_fourcc(*'mp4v')
#             temp_output = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
#             temp_path = temp_output.name
#             temp_output.close()
            
#             out = cv2.VideoWriter(temp_path, fourcc, fps, (width, height))
            
#             ret, first_frame = cap.read()
#             if ret:
#                 icon_positions = self.detect_icon_positions(first_frame, width, height)
#                 print(f"Will remove icons from {len(icon_positions)} position")
#                 cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            
#             frame_count = 0
#             last_progress = 0
            
#             while True:
#                 ret, frame = cap.read()
#                 if not ret:
#                     break
                
#                 frame_count += 1
#                 progress = int((frame_count / total_frames) * 100)
                
#                 if progress != last_progress:
#                     last_progress = progress
#                     conversion_status[task_id]['progress'] = progress
#                     conversion_status[task_id]['status_message'] = f'Removing top-center text... {progress}%'
                
#                 cleaned_frame = self.seamless_remove_icons(frame, icon_positions)
#                 out.write(cleaned_frame)
            
#             cap.release()
#             out.release()
            
#             print(f"✅ Processed {frame_count} frames")
#             return temp_path
            
#         except Exception as e:
#             print(f"Error in icon removal: {e}")
#             return None
    
#     def add_audio_to_video(self, video_path, audio_path, output_path):
#         """
#         Add mixed audio to video
#         """
#         try:
#             video = VideoFileClip(video_path)
#             audio = AudioFileClip(audio_path)
            
#             final_video = video.set_audio(audio)
            
#             final_video.write_videofile(
#                 output_path,
#                 codec='libx264',
#                 audio_codec='aac',
#                 fps=video.fps,
#                 preset='medium',
#                 threads=4,
#                 logger=None,
#                 verbose=False
#             )
            
#             video.close()
#             audio.close()
#             final_video.close()
            
#             return True
            
#         except Exception as e:
#             print(f"Error adding audio: {e}")
#             shutil.copy(video_path, output_path)
#             return False
    
#     def add_subscribe_at_end(self, video_path, output_path, task_id):
#         """
#         Add subscribe image ONLY at the very end of video
#         """
#         try:
#             conversion_status[task_id]['status_message'] = 'Adding subscribe button at end...'
            
#             video = VideoFileClip(video_path)
#             dur = video.duration
#             fps = video.fps
#             w, h = video.w, video.h
            
#             print(f"Adding subscribe overlay to {w}x{h} video")
            
#             clips = [video]
            
#             if self.img is not None:
#                 img_h, img_w = self.img.shape[:2]
                
#                 x = (w - img_w) // 2
#                 y = h - img_h - 30
                
#                 print(f"Subscribe image at bottom center: ({x}, {y})")
#                 print(f"Subscribe will appear in last 3 seconds")
                
#                 img_clip = ImageClip(self.img, transparent=True, duration=3.0)
#                 img_clip = img_clip.set_position((x, y))
#                 img_clip = img_clip.set_start(max(0, dur - 3))
#                 clips.append(img_clip)
            
#             final = CompositeVideoClip(clips, size=(w, h))
            
#             if video.audio is not None:
#                 final = final.set_audio(video.audio)
            
#             conversion_status[task_id]['status_message'] = 'Rendering final video...'
            
#             final.write_videofile(
#                 output_path,
#                 codec='libx264',
#                 audio_codec='aac',
#                 fps=fps,
#                 preset='medium',
#                 threads=4,
#                 logger=None,
#                 verbose=False
#             )
            
#             conversion_status[task_id]['progress'] = 100
            
#             video.close()
#             final.close()
            
#             return True
            
#         except Exception as e:
#             print(f"Error adding subscribe overlay: {e}")
#             return False
    
#     def add_level_overlay(self, video_path, output_path, task_id, level_number):
#         """
#         Add LEVEL image at TOP CENTER with perfectly centered text
#         """
#         try:
#             print(f"\n{'='*50}")
#             print(f"STARTING LEVEL OVERLAY - Level Number: {level_number}")
#             print(f"{'='*50}")
            
#             conversion_status[task_id]['status_message'] = f'Adding LEVEL {level_number} overlay...'
            
#             video = VideoFileClip(video_path)
#             dur = video.duration
#             w, h = video.w, video.h
            
#             print(f"Video size: {w}x{h}")
            
#             if self.level_pil_img is None:
#                 print("❌ LEVEL image not available")
#                 shutil.copy(video_path, output_path)
#                 video.close()
#                 return True
            
#             level_img = self.level_pil_img.copy()
#             original_img_width, original_img_height = level_img.size
            
#             number_text = str(level_number)
#             level_text = "LEVEL"
            
#             target_width = 450
#             target_height = int((target_width / original_img_width) * original_img_height)
            
#             level_img_resized = level_img.resize((target_width, target_height), Image.Resampling.LANCZOS)
#             print(f"Resized LEVEL image to: {target_width}x{target_height}")
            
#             draw = ImageDraw.Draw(level_img_resized)
            
#             # 40% padding (20% on each side)
#             padding_percent = 0.40
#             max_text_width = target_width * (1 - padding_percent)
#             max_text_height = target_height * (1 - padding_percent)
            
#             combined_text = f"{level_text} {number_text}"
#             optimal_font_size = self.find_perfect_font_size(combined_text, max_text_width, max_text_height)
#             print(f"Optimal font size: {optimal_font_size}px")
            
#             font = self.load_bold_font(optimal_font_size)
            
#             # Get text dimensions
#             bbox_full = draw.textbbox((0, 0), combined_text, font=font)
#             full_text_width = bbox_full[2] - bbox_full[0]
#             full_text_height = bbox_full[3] - bbox_full[1]
            
#             # PERFECT CENTER position
#             center_x = target_width // 2
#             center_y = target_height // 2
#             full_text_x = center_x - (full_text_width // 2)
#             full_text_y = center_y - (full_text_height // 2)
            
#             # White text (no outline)
#             text_color = (255, 255, 255)
            
#             # Get position for "LEVEL" text
#             bbox_level = draw.textbbox((0, 0), level_text, font=font)
#             level_width = bbox_level[2] - bbox_level[0]
            
#             level_x = full_text_x
#             level_y = full_text_y
#             space_width = draw.textlength(" ", font=font)
#             number_x = full_text_x + level_width + space_width
#             number_y = full_text_y
            
#             # Draw texts
#             draw.text((level_x, level_y), level_text, fill=text_color, font=font)
#             draw.text((number_x, number_y), number_text, fill=text_color, font=font)
            
#             print(f"✅ 'LEVEL {number_text}' drawn PERFECTLY CENTERED")
            
#             level_img_np = np.array(level_img_resized)
            
#             # Position at TOP CENTER of video
#             x_position = (w - target_width) // 2
#             y_position = 40  # 40px from top
            
#             print(f"Image position: ({x_position}, {y_position}) - TOP CENTER")
            
#             level_clip = ImageClip(level_img_np, transparent=True, duration=dur)
#             level_clip = level_clip.set_position((x_position, y_position))
            
#             final = CompositeVideoClip([video, level_clip], size=(w, h))
            
#             if video.audio is not None:
#                 final = final.set_audio(video.audio)
            
#             final.write_videofile(
#                 output_path,
#                 codec='libx264',
#                 audio_codec='aac',
#                 fps=video.fps,
#                 preset='medium',
#                 threads=4,
#                 logger=None,
#                 verbose=False
#             )
            
#             video.close()
#             final.close()
            
#             print(f"✅ LEVEL {level_number} overlay added successfully!")
#             return True
            
#         except Exception as e:
#             print(f"❌ Error adding LEVEL overlay: {e}")
#             shutil.copy(video_path, output_path)
#             return False
    
#     def find_perfect_font_size(self, text, max_width, max_height):
#         """
#         Find the largest font size that fits perfectly within the given dimensions
#         """
#         font_path = None
#         for path in ["C:\\Windows\\Fonts\\arialbd.ttf", "C:\\Windows\\Fonts\\arial.ttf"]:
#             if os.path.exists(path):
#                 font_path = path
#                 break
        
#         low, high = 10, 250
#         best_size = 10
        
#         while low <= high:
#             mid = (low + high) // 2
#             try:
#                 if font_path:
#                     font = ImageFont.truetype(font_path, mid)
#                 else:
#                     font = ImageFont.load_default()
                
#                 temp_img = Image.new('RGBA', (1, 1))
#                 temp_draw = ImageDraw.Draw(temp_img)
#                 bbox = temp_draw.textbbox((0, 0), text, font=font)
#                 text_width = bbox[2] - bbox[0]
#                 text_height = bbox[3] - bbox[1]
                
#                 if text_width <= max_width and text_height <= max_height:
#                     best_size = mid
#                     low = mid + 1
#                 else:
#                     high = mid - 1
#             except:
#                 high = mid - 1
        
#         return max(20, best_size)
    
#     def load_bold_font(self, font_size):
#         """
#         Load a BOLD font for better visibility
#         """
#         try:
#             font_paths = [
#                 "C:\\Windows\\Fonts\\arialbd.ttf",
#                 "C:\\Windows\\Fonts\\segoeuib.ttf",
#                 "C:\\Windows\\Fonts\\arial.ttf"
#             ]
#             for font_path in font_paths:
#                 if os.path.exists(font_path):
#                     font = ImageFont.truetype(font_path, font_size)
#                     print(f"✅ Loaded font: {font_path} (size: {font_size})")
#                     return font
            
#             print(f"⚠️ Using default font")
#             return ImageFont.load_default()
#         except Exception as e:
#             print(f"⚠️ Font error: {e}")
#             return ImageFont.load_default()
    
#     def convert(self, input_path, output_path, task_id, level_number=298):
#         try:
#             conversion_status[task_id] = {
#                 'status': 'processing', 
#                 'progress': 0, 
#                 'status_message': 'Starting video conversion...'
#             }
            
#             # STEP 1: Adjust video speed to 20 seconds
#             conversion_status[task_id]['status_message'] = 'Adjusting video speed...'
#             conversion_status[task_id]['progress'] = 2
            
#             temp_speed_adjusted_path = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
#             success_speed, speed_factor = self.adjust_video_speed(input_path, temp_speed_adjusted_path, task_id)
            
#             if not success_speed:
#                 temp_speed_adjusted_path = input_path
#                 speed_factor = 1.0
            
#             print(f"Speed factor: {speed_factor:.2f}x")
            
#             # STEP 2: Extract audio
#             conversion_status[task_id]['status_message'] = 'Extracting audio...'
#             conversion_status[task_id]['progress'] = 5
            
#             temp_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix='.wav').name
#             self.extract_audio_from_video(temp_speed_adjusted_path, temp_audio_path)
            
#             # STEP 3: Mix audio with background music (20%)
#             conversion_status[task_id]['status_message'] = 'Mixing audio with background music...'
#             conversion_status[task_id]['progress'] = 10
            
#             mixed_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix='.wav').name
#             self.mix_audio_with_background(temp_audio_path, mixed_audio_path, task_id, speed_factor)
            
#             # STEP 4: Remove top-center text
#             conversion_status[task_id]['status_message'] = 'Removing top-center text...'
#             conversion_status[task_id]['progress'] = 15
            
#             cleaned_video_path = self.process_video_remove_icons(temp_speed_adjusted_path, task_id)
            
#             if cleaned_video_path is None:
#                 raise Exception("Failed to remove text")
            
#             if temp_speed_adjusted_path != input_path and os.path.exists(temp_speed_adjusted_path):
#                 try:
#                     os.remove(temp_speed_adjusted_path)
#                 except:
#                     pass
            
#             # STEP 5: Center video
#             conversion_status[task_id]['status_message'] = 'Centering video...'
#             conversion_status[task_id]['progress'] = 60
            
#             centered_video_path = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
#             success_center = self.center_video_with_color_fill(cleaned_video_path, centered_video_path, task_id)
            
#             if not success_center:
#                 raise Exception("Failed to center video")
            
#             if os.path.exists(cleaned_video_path):
#                 try:
#                     os.remove(cleaned_video_path)
#                 except:
#                     pass
            
#             # STEP 6: Add mixed audio
#             conversion_status[task_id]['status_message'] = 'Adding audio to video...'
#             conversion_status[task_id]['progress'] = 80
            
#             temp_video_with_audio = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
#             self.add_audio_to_video(centered_video_path, mixed_audio_path, temp_video_with_audio)
            
#             if os.path.exists(centered_video_path):
#                 try:
#                     os.remove(centered_video_path)
#                 except:
#                     pass
            
#             # STEP 7: Add LEVEL overlay
#             conversion_status[task_id]['status_message'] = f'Adding LEVEL {level_number} overlay...'
#             conversion_status[task_id]['progress'] = 85
            
#             temp_video_with_level = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
#             success_level = self.add_level_overlay(temp_video_with_audio, temp_video_with_level, task_id, level_number)
            
#             if os.path.exists(temp_video_with_audio):
#                 try:
#                     os.remove(temp_video_with_audio)
#                 except:
#                     pass
            
#             if not success_level:
#                 temp_video_with_level = temp_video_with_audio
            
#             # STEP 8: Add subscribe button
#             success = self.add_subscribe_at_end(temp_video_with_level, output_path, task_id)
            
#             if temp_video_with_level != temp_video_with_audio and os.path.exists(temp_video_with_level):
#                 try:
#                     os.remove(temp_video_with_level)
#                 except:
#                     pass
            
#             for temp_file in [temp_audio_path, mixed_audio_path]:
#                 if os.path.exists(temp_file):
#                     try:
#                         os.remove(temp_file)
#                     except:
#                         pass
            
#             if success:
#                 speed_info = f" (sped up {speed_factor:.2f}x to 20s)" if speed_factor != 1.0 else ""
#                 conversion_status[task_id] = {
#                     'status': 'completed', 
#                     'progress': 100,
#                     'output_path': output_path,
#                     'status_message': f'Complete! Video converted to 20 seconds{speed_info}, LEVEL {level_number} added!'
#                 }
#                 print(f"✅ Done! LEVEL {level_number} added successfully!")
#                 return True
#             else:
#                 raise Exception("Failed to add subscribe overlay")
            
#         except Exception as e:
#             conversion_status[task_id] = {
#                 'status': 'failed', 
#                 'error': str(e),
#                 'status_message': f'Error: {str(e)}'
#             }
#             print(f"Error: {e}")
#             return False

# # Routes
# def allowed_file(f):
#     return '.' in f and f.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/upload', methods=['POST'])
# def upload():
#     if 'video' not in request.files:
#         return jsonify({'error': 'No video'}), 400
    
#     file = request.files['video']
#     if file.filename == '':
#         return jsonify({'error': 'No file'}), 400
    
#     if not allowed_file(file.filename):
#         return jsonify({'error': 'Invalid type'}), 400
    
#     level_number = request.form.get('level_number', 298)
#     try:
#         level_number = int(level_number)
#     except:
#         level_number = 298
    
#     print(f"📝 Received level number: {level_number}")
    
#     task_id = str(uuid.uuid4())
#     fname = secure_filename(f"{task_id}_{file.filename}")
#     in_path = os.path.join(app.config['UPLOAD_FOLDER'], fname)
#     file.save(in_path)
    
#     out_path = os.path.join(app.config['OUTPUT_FOLDER'], f"{task_id}_output.mp4")
    
#     converter = YouTubeShortsConverter()
#     thread = threading.Thread(target=converter.convert, args=(in_path, out_path, task_id, level_number))
#     thread.daemon = True
#     thread.start()
    
#     return jsonify({'task_id': task_id})

# @app.route('/status/<task_id>')
# def status(task_id):
#     return jsonify(conversion_status.get(task_id, {'error': 'not found'}))

# @app.route('/download/<task_id>')
# def download(task_id):
#     s = conversion_status.get(task_id)
#     if not s or s['status'] != 'completed':
#         return jsonify({'error': 'not ready'}), 400
#     return send_file(s['output_path'], as_attachment=True)

# @app.route('/preview/<task_id>')
# def preview(task_id):
#     s = conversion_status.get(task_id)
#     if not s or s['status'] != 'completed':
#         return jsonify({'error': 'not ready'}), 400
#     return send_file(s['output_path'], mimetype='video/mp4')

# if __name__ == '__main__':
#     app.run(debug=True, host='0.0.0.0', port=5000)








from flask import Flask, render_template, request, jsonify, send_file, url_for
import cv2
import numpy as np
import os
from werkzeug.utils import secure_filename
import threading
import time
from pathlib import Path
import uuid
import secrets
from moviepy.editor import VideoFileClip, CompositeVideoClip, ImageClip, ColorClip, AudioFileClip, CompositeAudioClip
from moviepy.audio.fx.all import audio_fadein, audio_fadeout
from PIL import Image, ImageDraw, ImageFont
import tempfile
import shutil

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(32)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['ICON_FOLDER'] = r'C:\Hetvi\video-editing\icons'
app.config['ICON_FOLDER'] = 'icons'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv', 'webm'}
app.config['TARGET_DURATION'] = 20

Path(app.config['UPLOAD_FOLDER']).mkdir(parents=True, exist_ok=True)
Path(app.config['OUTPUT_FOLDER']).mkdir(parents=True, exist_ok=True)

conversion_status = {}

class YouTubeShortsConverter:
    def __init__(self):
        # Load subscribe image
        img_path = os.path.join(app.config['ICON_FOLDER'], 'Subscribe.png')
        if os.path.exists(img_path):
            pil_img = Image.open(img_path)
            target_width = 400
            original_width, original_height = pil_img.size
            new_width = target_width
            new_height = int(original_height * (target_width / original_width))
            pil_img_resized = pil_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            if pil_img_resized.mode == 'RGBA':
                self.img = np.array(pil_img_resized)
            else:
                pil_img_rgba = pil_img_resized.convert('RGBA')
                self.img = np.array(pil_img_rgba)
            print(f"✅ Loaded subscribe image")
        else:
            self.img = None
            print("❌ Subscribe.png not found")
        
        # Load LEVEL image
        self.level_image_path = os.path.join(app.config['ICON_FOLDER'], 'New LEVEL.png')
        if os.path.exists(self.level_image_path):
            self.level_pil_img = Image.open(self.level_image_path).convert('RGBA')
            print(f"✅ Loaded LEVEL image")
        else:
            self.level_pil_img = None
            print(f"❌ LEVEL.png not found")
        
        # Background music path
        # self.background_music_path = r'C:\Hetvi\video-editing\music\bgmusic.mp3'
        self.background_music_path = os.path.join('music', 'bgmusic.mp3')
        if os.path.exists(self.background_music_path):
            print(f"✅ Background music FOUND")
        else:
            print(f"❌ Background music NOT FOUND")
    
    def adjust_video_speed(self, input_path, output_path, task_id):
        """Adjust video speed to exactly 20 seconds"""
        try:
            video = VideoFileClip(input_path)
            original_duration = video.duration
            target_duration = app.config['TARGET_DURATION']
            
            print(f"Original duration: {original_duration:.2f}s, Target: {target_duration}s")
            
            if original_duration > target_duration:
                speed_factor = original_duration / target_duration
                if speed_factor > 5:
                    speed_factor = 5
                print(f"Speeding up by {speed_factor:.2f}x")
                
                # Speed up video (this automatically handles audio)
                sped_up_video = video.speedx(factor=speed_factor)
                temp_with_audio = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
                sped_up_video.write_videofile(
                    temp_with_audio,
                    codec='libx264',
                    audio_codec='aac',
                    fps=video.fps,
                    preset='medium',
                    threads=4,
                    logger=None,
                    verbose=False
                )
                video.close()
                sped_up_video.close()
                return True, speed_factor, temp_with_audio
            else:
                print("No speed adjustment needed")
                video.close()
                return True, 1.0, input_path
        except Exception as e:
            print(f"Error: {e}")
            return False, 1.0, input_path
    
    def get_edge_colors(self, frame):
        h, w = frame.shape[:2]
        top_edge = frame[0:10, :]
        bottom_edge = frame[h-10:h, :]
        top_color = np.mean(top_edge, axis=(0, 1)).astype(int)
        bottom_color = np.mean(bottom_edge, axis=(0, 1)).astype(int)
        top_color_rgb = (int(top_color[2]), int(top_color[1]), int(top_color[0]))
        bottom_color_rgb = (int(bottom_color[2]), int(bottom_color[1]), int(bottom_color[0]))
        return top_color_rgb, bottom_color_rgb
    
    def seamless_remove_icons(self, frame, icon_positions):
        result = frame.copy()
        h, w = frame.shape[:2]
        mask = np.zeros((h, w), dtype=np.uint8)
        for (x, y, icon_w, icon_h) in icon_positions:
            x = max(0, min(x, w))
            y = max(0, min(y, h))
            icon_w = min(icon_w, w - x)
            icon_h = min(icon_h, h - y)
            if icon_w > 0 and icon_h > 0:
                mask[y:y+icon_h, x:x+icon_w] = 255
        if np.any(mask):
            result = cv2.inpaint(result, mask, 8, cv2.INPAINT_NS)
        return result
    
    def detect_icon_positions(self, frame, video_w, video_h):
        return [(video_w // 2 - 150, 5, 300, 80)]
    
    def mix_audio_with_background(self, original_audio_path, output_audio_path, task_id, speed_factor=1.0):
        """Mix original audio with background music - FIXED VERSION"""
        try:
            if not os.path.exists(self.background_music_path):
                print("⚠️ No background music file found")
                if os.path.exists(original_audio_path):
                    shutil.copy(original_audio_path, output_audio_path)
                return output_audio_path
            
            print(f"🎵 MIXING AUDIO: Original 100% + Background 40%")
            
            # Load original audio
            original_audio = AudioFileClip(original_audio_path)
            
            # Get video duration
            video_duration = original_audio.duration / speed_factor
            print(f"   Video duration: {video_duration:.2f}s")
            print(f"   Speed factor: {speed_factor:.2f}x")
            
            # For audio speed change, we need to use a different approach
            # Create a temporary video clip with the audio, speed it up, then extract audio
            if speed_factor != 1.0:
                print(f"   Speeding up audio by {speed_factor:.2f}x using video method...")
                # Create a temporary video with this audio
                temp_video = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
                # Create a blank video with the audio
                from moviepy.editor import ColorClip
                blank_video = ColorClip(size=(100, 100), color=(0,0,0), duration=original_audio.duration)
                blank_video = blank_video.set_audio(original_audio)
                # Speed up the video (which speeds up audio)
                sped_up_video = blank_video.speedx(factor=speed_factor)
                # Extract the sped up audio
                sped_up_video.write_videofile(temp_video, fps=1, verbose=False, logger=None)
                sped_up_audio = AudioFileClip(temp_video)
                original_audio = sped_up_audio
                # Clean up
                blank_video.close()
                sped_up_video.close()
                try:
                    os.remove(temp_video)
                except:
                    pass
                print(f"   ✅ Audio sped up successfully")
            
            # Trim to exact duration
            original_audio = original_audio.subclip(0, video_duration)
            
            # Load background music
            bg_music = AudioFileClip(self.background_music_path)
            
            # Loop background music if needed
            if bg_music.duration < video_duration:
                loops = int(video_duration / bg_music.duration) + 1
                bg_music_looped = bg_music
                for _ in range(loops - 1):
                    bg_music_looped = bg_music_looped + bg_music
                bg_music = bg_music_looped
                print(f"   Looped background music {loops} times")
            
            # Trim background music
            bg_music = bg_music.subclip(0, video_duration)
            
            # Set volumes
            original_audio = original_audio.volumex(1.0)  # 100%
            bg_music = bg_music.volumex(0.4)  # 40%
            
            # Mix
            mixed_audio = CompositeAudioClip([original_audio, bg_music])
             
            # Write to file
            mixed_audio.write_audiofile(
                output_audio_path,
                fps=44100,
                nbytes=2,
                verbose=False,
                logger=None
            )
            
            original_audio.close()
            bg_music.close()
            mixed_audio.close()
            
            print(f"✅ Audio mixed successfully! Background at 20%")
            return output_audio_path
            
        except Exception as e:
            print(f"❌ Error mixing audio: {e}")
            import traceback
            traceback.print_exc()
            if os.path.exists(original_audio_path):
                shutil.copy(original_audio_path, output_audio_path)
            return output_audio_path
    
    def extract_audio_from_video(self, video_path, audio_output_path):
        try:
            video = VideoFileClip(video_path)
            if video.audio is not None:
                video.audio.write_audiofile(
                    audio_output_path,
                    fps=44100,
                    nbytes=2,
                    verbose=False,
                    logger=None
                )
                video.close()
                print(f"✅ Audio extracted")
                return True
            video.close()
            return False
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    def center_video_with_color_fill(self, input_path, output_path, task_id):
        try:
            video = VideoFileClip(input_path)
            original_w, original_h = video.w, video.h
            target_w, target_h = 1080, 1920
            
            scale = min(target_w / original_w, target_h / original_h)
            new_w, new_h = int(original_w * scale), int(original_h * scale)
            resized_video = video.resize((new_w, new_h))
            
            first_frame = resized_video.get_frame(0)
            frame_bgr = cv2.cvtColor(first_frame, cv2.COLOR_RGB2BGR)
            top_color_rgb, bottom_color_rgb = self.get_edge_colors(frame_bgr)
            
            vertical_padding = target_h - new_h
            top_padding = vertical_padding // 2
            bottom_padding = vertical_padding - top_padding
            
            top_bg = ColorClip(size=(target_w, top_padding), color=top_color_rgb).set_duration(video.duration) if top_padding > 0 else None
            bottom_bg = ColorClip(size=(target_w, bottom_padding), color=bottom_color_rgb).set_duration(video.duration) if bottom_padding > 0 else None
            
            video_x = (target_w - new_w) // 2
            video_y = top_padding
            positioned_video = resized_video.set_position((video_x, video_y))
            
            clips = [positioned_video]
            if top_bg:
                clips.append(top_bg.set_position((0, 0)))
            if bottom_bg:
                clips.append(bottom_bg.set_position((0, target_h - bottom_padding)))
            
            final = CompositeVideoClip(clips, size=(target_w, target_h))
            if video.audio:
                final = final.set_audio(video.audio)
            
            final.write_videofile(output_path, codec='libx264', audio_codec='aac', fps=video.fps, preset='medium', threads=4, logger=None, verbose=False)
            video.close()
            final.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    def process_video_remove_icons(self, input_path, task_id):
        try:
            cap = cv2.VideoCapture(input_path)
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            temp_path = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
            out = cv2.VideoWriter(temp_path, fourcc, fps, (width, height))
            
            ret, first_frame = cap.read()
            if ret:
                icon_positions = self.detect_icon_positions(first_frame, width, height)
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            
            frame_count = 0
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                frame_count += 1
                progress = int((frame_count / total_frames) * 100)
                if progress % 10 == 0:
                    conversion_status[task_id]['progress'] = progress
                cleaned_frame = self.seamless_remove_icons(frame, icon_positions)
                out.write(cleaned_frame)
            
            cap.release()
            out.release()
            return temp_path
        except Exception as e:
            print(f"Error: {e}")
            return None
    
    def add_audio_to_video(self, video_path, audio_path, output_path):
        try:
            video = VideoFileClip(video_path)
            audio = AudioFileClip(audio_path)
            final = video.set_audio(audio)
            final.write_videofile(output_path, codec='libx264', audio_codec='aac', fps=video.fps, preset='medium', threads=4, logger=None, verbose=False)
            video.close()
            audio.close()
            final.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            shutil.copy(video_path, output_path)
            return False
    
    def add_subscribe_at_end(self, video_path, output_path, task_id):
        try:
            video = VideoFileClip(video_path)
            dur, fps, w, h = video.duration, video.fps, video.w, video.h
            
            clips = [video]
            if self.img is not None:
                img_h, img_w = self.img.shape[:2]
                x = (w - img_w) // 2
                y = h - img_h - 30
                img_clip = ImageClip(self.img, transparent=True, duration=3.0).set_position((x, y)).set_start(max(0, dur - 3))
                clips.append(img_clip)
            
            final = CompositeVideoClip(clips, size=(w, h))
            if video.audio:
                final = final.set_audio(video.audio)
            
            final.write_videofile(output_path, codec='libx264', audio_codec='aac', fps=fps, preset='medium', threads=4, logger=None, verbose=False)
            video.close()
            final.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    # def add_level_overlay(self, video_path, output_path, task_id, level_number):
    #     try:
    #         video = VideoFileClip(video_path)
    #         dur, w, h = video.duration, video.w, video.h
            
    #         if self.level_pil_img is None:
    #             shutil.copy(video_path, output_path)
    #             video.close()
    #             return True
            
    #         level_img = self.level_pil_img.copy()
    #         ow, oh = level_img.size
    #         target_w, target_h = 280, int((280 / ow) * oh)
    #         level_img = level_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
            
    #         draw = ImageDraw.Draw(level_img)
    #         text = f"LEVEL {level_number}"
            
    #         # Find font size that fits
    #         font_size =70
    #         try:
    #             for size in range(80, 20, -5):
    #                 font = ImageFont.truetype("C:\\Windows\\Fonts\\arialbd.ttf", size) if os.path.exists("C:\\Windows\\Fonts\\arialbd.ttf") else ImageFont.load_default()
    #                 bbox = draw.textbbox((0, 0), text, font=font)
    #                 if bbox[2] - bbox[0] <= target_w * 0.6 and bbox[3] - bbox[1] <= target_h * 0.6:
    #                     font_size = size
    #                     break
    #         except:
    #             font_size = 50
            
    #         font = ImageFont.truetype("C:\\Windows\\Fonts\\arialbd.ttf", font_size) if os.path.exists("C:\\Windows\\Fonts\\arialbd.ttf") else ImageFont.load_default()
    #         bbox = draw.textbbox((0, 0), text, font=font)
    #         tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    #         x = (target_w - tw) // 2
    #         y = (target_h - th) // 2
            
    #         draw.text((x, y), text, fill=(255, 255, 255), font=font)
            
    #         level_np = np.array(level_img)
    #         x_pos = (w - target_w) // 2
    #         y_pos = 80
            
    #         level_clip = ImageClip(level_np, transparent=True, duration=dur).set_position((x_pos, y_pos))
    #         final = CompositeVideoClip([video, level_clip], size=(w, h))
    #         if video.audio:
    #             final = final.set_audio(video.audio)
            
    #         final.write_videofile(output_path, codec='libx264', audio_codec='aac', fps=video.fps, preset='medium', threads=4, logger=None, verbose=False)
    #         video.close()
    #         final.close()
    #         return True
    #     except Exception as e:
    #         print(f"Error: {e}")
    #         shutil.copy(video_path, output_path)
    #         return False
    
    # def add_level_overlay(self, video_path, output_path, task_id, level_number):
    #     try:
    #         video = VideoFileClip(video_path)
    #         dur, w, h = video.duration, video.w, video.h
            
    #         if self.level_pil_img is None:
    #             shutil.copy(video_path, output_path)
    #             video.close()
    #             return True
            
    #         level_img = self.level_pil_img.copy()
    #         ow, oh = level_img.size
            
    #         # SMALLER LEVEL IMAGE
    #         target_w, target_h = 220, int((220 / ow) * oh)
    #         level_img = level_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
            
    #         draw = ImageDraw.Draw(level_img)
    #         text = f"LEVEL {level_number}"
            
    #         # Calibri Bold font paths
    #         calibri_bold_paths = [
    #             "C:\\Windows\\Fonts\\calibrib.ttf",
    #             "C:\\Windows\\Fonts\\calibri.ttf",
    #             "C:\\Windows\\Fonts\\arialbd.ttf",
    #         ]
            
    #         font = None
    #         for font_path in calibri_bold_paths:
    #             if os.path.exists(font_path):
    #                 try:
    #                     font = ImageFont.truetype(font_path, 35)
    #                     print(f"✅ Using font: {font_path}")
    #                     break
    #                 except:
    #                     continue
            
    #         if font is None:
    #             font = ImageFont.load_default()
    #             print("⚠️ Using default font")
            
    #         # Find smaller font size
    #         font_size = 28
    #         for size in range(38, 16, -2):
    #             try:
    #                 if os.path.exists(calibri_bold_paths[0]):
    #                     test_font = ImageFont.truetype(calibri_bold_paths[0], size)
    #                 else:
    #                     test_font = font
    #                 bbox = draw.textbbox((0, 0), text, font=test_font)
    #                 text_w = bbox[2] - bbox[0]
    #                 text_h = bbox[3] - bbox[1]
    #                 if text_w <= target_w * 0.6 and text_h <= target_h * 0.6:
    #                     font_size = size
    #                     if os.path.exists(calibri_bold_paths[0]):
    #                         font = ImageFont.truetype(calibri_bold_paths[0], font_size)
    #                     break
    #             except Exception:
    #                 continue
            
    #         # Get text dimensions
    #         bbox = draw.textbbox((0, 0), text, font=font)
    #         text_w = bbox[2] - bbox[0]
    #         text_h = bbox[3] - bbox[1]
            
    #         # Add padding around text
    #         padding_left = 20
    #         padding_right = 20
    #         padding_top = 15
    #         padding_bottom = 15
            
    #         # Calculate position with padding
    #         total_width = text_w + padding_left + padding_right
    #         total_height = text_h + padding_top + padding_bottom
            
    #         x = (target_w - total_width) // 2 + padding_left
    #         y = (target_h - total_height) // 2 + padding_top
            
    #         # Draw white text
    #         draw.text((x, y), text, fill=(255, 255, 255), font=font)
            
    #         level_np = np.array(level_img)
            
    #         # Position at top center - MORE SPACE AT TOP
    #         x_pos = (w - target_w) // 2
    #         y_pos = 200
            
    #         level_clip = ImageClip(level_np, transparent=True, duration=dur).set_position((x_pos, y_pos))
    #         final = CompositeVideoClip([video, level_clip], size=(w, h))
            
    #         if video.audio:
    #             final = final.set_audio(video.audio)
            
    #         final.write_videofile(output_path, codec='libx264', audio_codec='aac', fps=video.fps, preset='medium', threads=4, logger=None, verbose=False)
    #         video.close()
    #         final.close()
    #         return True
    #     except Exception as e:
    #         print(f"Error adding level overlay: {e}")
    #         import traceback
    #         traceback.print_exc()
    #         shutil.copy(video_path, output_path)
    #         return False
        


    def add_level_overlay(self, video_path, output_path, task_id, level_number):
        try:
            video = VideoFileClip(video_path)
            dur, w, h = video.duration, video.w, video.h
            
            if self.level_pil_img is None:
                shutil.copy(video_path, output_path)
                video.close()
                return True
            
            level_img = self.level_pil_img.copy()
            ow, oh = level_img.size
            
            # IMAGE SIZE - matching reference (smaller, elegant)
            target_w, target_h = 260, int((260 / ow) * oh)
            level_img = level_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
            
            draw = ImageDraw.Draw(level_img)
            text = f"LEVEL {level_number}"
            
            # Calibri Bold font (clean, professional look)
            font_paths = [
                "C:\\Windows\\Fonts\\calibrib.ttf",
                "C:\\Windows\\Fonts\\calibri.ttf",
                "C:\\Windows\\Fonts\\arialbd.ttf",
            ]
            
            font = None
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        # Font size 36 - clean and readable
                        font = ImageFont.truetype(font_path, 36)
                        print(f"✅ Using font: {font_path}")
                        break
                    except:
                        continue
            
            if font is None:
                font = ImageFont.load_default()
                print("⚠️ Using default font")
            
            # Get text dimensions
            bbox = draw.textbbox((0, 0), text, font=font)
            text_w = bbox[2] - bbox[0]
            text_h = bbox[3] - bbox[1]
            
            # Add padding around text (like reference image)
            padding_left = 20
            padding_right = 20
            padding_top = 12
            padding_bottom = 12
            
            # Calculate centered position
            total_width = text_w + padding_left + padding_right
            total_height = text_h + padding_top + padding_bottom
            
            x = (target_w - total_width) // 2 + padding_left
            y = (target_h - total_height) // 2 + padding_top
            
            # Draw clean white text (no outline, like reference)
            draw.text((x, y), text, fill=(255, 255, 255), font=font)
            
            level_np = np.array(level_img)
            
            # Position at top center - matching reference spacing
            x_pos = (w - target_w) // 2
            y_pos = 200  # Space from top like reference image
            
            level_clip = ImageClip(level_np, transparent=True, duration=dur).set_position((x_pos, y_pos))
            final = CompositeVideoClip([video, level_clip], size=(w, h))
            
            if video.audio:
                final = final.set_audio(video.audio)
            
            final.write_videofile(output_path, codec='libx264', audio_codec='aac', fps=video.fps, preset='medium', threads=4, logger=None, verbose=False)
            video.close()
            final.close()
            return True
        except Exception as e:
            print(f"Error adding level overlay: {e}")
            import traceback
            traceback.print_exc()
            shutil.copy(video_path, output_path)
            return False



    def convert(self, input_path, output_path, task_id, level_number=298):
        try:
            conversion_status[task_id] = {'status': 'processing', 'progress': 0, 'status_message': 'Starting...'}
            
            # Extract original audio
            conversion_status[task_id]['status_message'] = 'Extracting audio...'
            original_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix='.wav').name
            self.extract_audio_from_video(input_path, original_audio_path)
            
            # Adjust video speed
            conversion_status[task_id]['status_message'] = 'Adjusting speed...'
            temp_video = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
            success, speed_factor, video_with_audio = self.adjust_video_speed(input_path, temp_video, task_id)
            
            print(f"Speed factor: {speed_factor:.2f}x")
            
            # Mix audio with background music
            conversion_status[task_id]['status_message'] = 'Mixing audio with background music...'
            mixed_audio = tempfile.NamedTemporaryFile(delete=False, suffix='.wav').name
            self.mix_audio_with_background(original_audio_path, mixed_audio, task_id, speed_factor)
            
            # Remove icons
            conversion_status[task_id]['status_message'] = 'Removing text...'
            cleaned = self.process_video_remove_icons(video_with_audio, task_id)
            if not cleaned:
                raise Exception("Failed to remove text")
            
            # Center video
            conversion_status[task_id]['status_message'] = 'Centering video...'
            centered = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
            if not self.center_video_with_color_fill(cleaned, centered, task_id):
                raise Exception("Failed to center")
            
            # Add mixed audio
            conversion_status[task_id]['status_message'] = 'Adding audio...'
            with_audio = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
            self.add_audio_to_video(centered, mixed_audio, with_audio)
            
            # Add LEVEL overlay
            conversion_status[task_id]['status_message'] = f'Adding LEVEL {level_number}...'
            with_level = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
            self.add_level_overlay(with_audio, with_level, task_id, level_number)
            
            # Add subscribe button
            conversion_status[task_id]['status_message'] = 'Adding subscribe button...'
            success = self.add_subscribe_at_end(with_level, output_path, task_id)
            
            # Cleanup
            for f in [original_audio_path, mixed_audio, video_with_audio, cleaned, centered, with_audio, with_level]:
                try:
                    if f and f != input_path and os.path.exists(f):
                        os.remove(f)
                except:
                    pass
            
            if success:
                conversion_status[task_id] = {'status': 'completed', 'progress': 100, 'output_path': output_path, 'status_message': 'Complete! Background music at 20%'}
                print(f"\n{'='*50}")
                print(f"✅ DONE! Video processed successfully!")
                print(f"   - Your voice: {speed_factor:.2f}x speed, 100% volume")
                print(f"   - Background music: 20% volume, normal speed")
                print(f"{'='*50}\n")
                return True
            else:
                raise Exception("Failed")
        except Exception as e:
            conversion_status[task_id] = {'status': 'failed', 'error': str(e)}
            print(f"Error: {e}")
            return False

# Routes
def allowed_file(f):
    return '.' in f and f.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'video' not in request.files:
        return jsonify({'error': 'No video'}), 400
    file = request.files['video']
    if file.filename == '':
        return jsonify({'error': 'No file'}), 400
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid type'}), 400
    
    level_number = request.form.get('level_number', 298)
    try:
        level_number = int(level_number)
    except:
        level_number = 298
    
    task_id = str(uuid.uuid4())
    in_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(f"{task_id}_{file.filename}"))
    file.save(in_path)
    out_path = os.path.join(app.config['OUTPUT_FOLDER'], f"{task_id}_output.mp4")
    
    converter = YouTubeShortsConverter()
    thread = threading.Thread(target=converter.convert, args=(in_path, out_path, task_id, level_number))
    thread.daemon = True
    thread.start()
    
    return jsonify({'task_id': task_id})

@app.route('/status/<task_id>')
def status(task_id):
    return jsonify(conversion_status.get(task_id, {'error': 'not found'}))

@app.route('/download/<task_id>')
def download(task_id):
    s = conversion_status.get(task_id)
    if not s or s['status'] != 'completed':
        return jsonify({'error': 'not ready'}), 400
    return send_file(s['output_path'], as_attachment=True)

@app.route('/preview/<task_id>')
def preview(task_id):
    s = conversion_status.get(task_id)
    if not s or s['status'] != 'completed':
        return jsonify({'error': 'not ready'}), 400
    return send_file(s['output_path'], mimetype='video/mp4')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


