import os 
import shutil 
import logging 
 
# Setup logging 
logging.basicConfig(filename='file_organizer.log', level=logging.INFO,  
                    format='%(asctime)s - %(levelname)s - %(message)s') 
 
# Path to your Downloads folder 
downloads_folder = os.path.expanduser('~/Downloads') 
 
# Create a dictionary to define folders for file types 
file_types = { 
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'], 
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'], 
    'Music': ['.mp3', '.wav', '.flac'], 
    'Videos': ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv'], 
    'Movies': ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv'], 
    'Archives': ['.zip', '.rar', '.tar', '.gz'], 
    'Others': []  # For files that don't match any category 
} 
 
# Size threshold in bytes (e.g., 100 MB) 
size_threshold = 100 * 1024 * 1024 
 
# Create directories for each file type if they don't exist 
for folder in file_types.keys(): 
  
    folder_path = os.path.join(downloads_folder, folder) 
    os.makedirs(folder_path, exist_ok=True) 
 
# Organize files 
for filename in os.listdir(downloads_folder): 
    file_path = os.path.join(downloads_folder, filename) 
     
    if os.path.isfile(file_path): 
        try: 
            # Get the file extension 
            _, ext = os.path.splitext(filename) 
 
            # Move to 'Large Files' if file size exceeds threshold 
            if os.path.getsize(file_path) > size_threshold: 
                target_folder = os.path.join(downloads_folder, 'Large Files') 
                os.makedirs(target_folder, exist_ok=True)  # Ensure the folder exists 
                shutil.move(file_path, target_folder) 
                logging.info(f'Moved large file: {filename} to Large Files') 
                continue 
             
            # Move the file to the appropriate folder 
            moved = False 
            for folder, extensions in file_types.items(): 
                if ext.lower() in extensions: 
                    shutil.move(file_path, os.path.join(downloads_folder, folder, filename)) 
                    logging.info(f'Moved file: {filename} to {folder}') 
                    moved = True 
                    break 
             
            # Move to 'Others' if no match found 
            if not moved: 
 
                others_folder = os.path.join(downloads_folder, 'Others') 
                os.makedirs(others_folder, exist_ok=True)  # Ensure the folder exists 
                shutil.move(file_path, os.path.join(others_folder, filename)) 
                logging.info(f'Moved unclassified file: {filename} to Others') 
         
        except Exception as e: 
            logging.error(f'Error moving file: {filename}. Reason: {e}') 
 
print("Files organized successfully! Check 'file_organizer.log' for details.") 