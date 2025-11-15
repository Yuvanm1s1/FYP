

# import spacy
# import os
# from PIL import Image

# # Load spaCy model
# nlp = spacy.load("en_core_web_sm")

# # --- MODIFIED PATH FINDING ---
# # Using the current working directory as the base.
# # This is often more reliable than using __file__.
# BASE_DIR = os.getcwd() 
# PICTO_DIR = os.path.join(BASE_DIR, 'sclera_symbols')

# # --- ADDED DEBUG PRINT ---
# print(f"✅ Script is running from base directory: {BASE_DIR}")
# print(f"👀 Expecting pictograms to be in: {PICTO_DIR}")
# if not os.path.isdir(PICTO_DIR):
#     print(f"🚨 WARNING: The directory above does not seem to exist!")

# # Keyword mapping
# keyword_map = {
#     "eat": "eat_1.png", "food": "eat_1.png", "ride": "cycle.png",
#     "cycle": "cycle.png", "bicycle": "bicycle.png", "bike": "bicycle.png",
#     "go": "go.png", "apple": "apple.png", "tomorrow": "tomorrow.png",
# }
# # Negation words
# negation_words = {"no", "not", "don't", "dont", "never", "nothing", "none", "cannot", "can't", "won't"}


# def contains_negation(sentence):
#     doc = nlp(sentence.lower())
#     for token in doc:
#         if token.text in negation_words or token.dep_ == 'neg':
#             print(f"Negation detected: {token.text}")
#             return True
#     return False


# def extract_content_words(sentence):
#     doc = nlp(sentence)
#     words = [
#         token.lemma_.lower() 
#         for token in doc 
#         if token.pos_ in ["NOUN", "VERB"] and token.text.lower() not in negation_words
#     ]
#     print("Extracted content words:", words)
#     return words


# def get_pictogram_paths(words):
#     paths = []
#     for word in words:
#         mapped_file = keyword_map.get(word)
#         if mapped_file:
#             path = os.path.join(PICTO_DIR, mapped_file)
#             if os.path.exists(path):
#                 print(f"Found pictogram for '{word}': {mapped_file}")
#                 paths.append(path)
#             else:
#                 print(f"❌ Pictogram file not found for '{word}' at: {path}")
#         else:
#             print(f"🤷 No mapping defined for '{word}'")
#     return paths


# def display_pictograms(paths, add_cross=False):
#     if not paths and not add_cross:
#         print("No pictograms found.")
#         return

#     images = [Image.open(p).convert("RGBA") for p in paths]

#     if add_cross:
#         negation_symbol_filename = "x.webp"
#         x_path = os.path.join(PICTO_DIR, negation_symbol_filename)
        
#         print(f"Attempting to find negation symbol at: {x_path}")

#         if os.path.exists(x_path):
#             x_img = Image.open(x_path).convert("RGBA")
#             target_height = max(img.height for img in images) if images else 100
            
#             ratio = target_height / float(x_img.size[1])
#             target_width = int((float(x_img.size[0]) * float(ratio)))
#             x_img = x_img.resize((target_width, target_height))
            
#             images.insert(0, x_img)
#             print(f"✅ Added '{negation_symbol_filename}' to the image sequence.")
#         else:
#             print(f"❌ ERROR: Negation symbol NOT FOUND at the path above.")
#             # We don't return here, so it will still generate the image without the 'X'

#     if not images:
#         return

#     widths, heights = zip(*(img.size for img in images))
#     total_width = sum(widths)
#     max_height = max(heights)
    
#     combined = Image.new("RGBA", (total_width, max_height), (255, 255, 255, 255))

#     x_offset = 0
#     for img in images:
#         combined.paste(img, (x_offset, 0), img)
#         x_offset += img.width

#     output_path = "output.png"
#     combined.convert("RGB").save(output_path)
#     print(f"🖼️ Saved final image to {output_path}")
#     os.startfile(output_path)


# # -------------------------
# if __name__ == "__main__":
#     # sentence = "I don't want to eat an apple"
#     sentence = "Hi what are u doing"
#     negation = contains_negation(sentence)
#     words = extract_content_words(sentence)
#     picto_paths = get_pictogram_paths(words)
#     display_pictograms(picto_paths, add_cross=negation)



# import spacy
# import os
# import re
# from PIL import Image
# # --- CHANGE 1: Import numpy for manual similarity calculation ---
# import numpy as np

# # --- 1. SETUP ---

# # Load the medium spaCy model with word vectors.
# try:
#     nlp = spacy.load("en_core_web_md")
# except OSError:
#     print("❌ Model 'en_core_web_md' not found.")
#     print("👉 Please run 'python -m spacy download en_core_web_md' in your terminal.")
#     exit()

# # Define the paths based on the script's location.
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# PICTO_DIR = os.path.join(BASE_DIR, 'sclera_symbols')

# # --- 2. HELPER FUNCTIONS for SEMANTIC SEARCH ---

# def clean_filename_to_words(filename):
#     """Turns a filename like 'riding_a_bicycle_1.png' into 'riding bicycle'."""
#     name = os.path.splitext(filename)[0]
#     name = re.sub(r'[_-]', ' ', name)
#     name = re.sub(r'\d+', '', name).strip()
#     return name

# def build_pictogram_index(directory):
#     """Scans the image directory and creates a "semantic index"."""
#     print("🧠 Building pictogram index... (this may take a moment on first run)")
#     if not os.path.isdir(directory):
#         print(f"❌ ERROR: Pictogram directory not found at {directory}")
#         return {}
#     index = {}
#     filenames = [f for f in os.listdir(directory) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
#     clean_texts = [clean_filename_to_words(f) for f in filenames]
#     for filename, doc in zip(filenames, nlp.pipe(clean_texts)):
#         if doc and doc.has_vector and doc.vector_norm:
#             index[filename] = doc.vector
#     print(f"✅ Index built with {len(index)} pictograms.")
#     return index

# def cosine_similarity(vec1, vec2):
#     """Helper function to calculate cosine similarity between two vectors."""
#     dot_product = np.dot(vec1, vec2)
#     norm_vec1 = np.linalg.norm(vec1)
#     norm_vec2 = np.linalg.norm(vec2)
#     if norm_vec1 == 0 or norm_vec2 == 0:
#         return 0.0
#     return dot_product / (norm_vec1 * norm_vec2)

# def find_best_pictogram(word, pictogram_index, similarity_threshold=0.6):
#     """Finds the best matching pictogram for a word using cosine similarity."""
#     word_doc = nlp(word)
#     if not word_doc.has_vector or not word_doc.vector_norm:
#         return None

#     best_match_file = None
#     highest_similarity = -1

#     # --- CHANGE 2: Manually calculate similarity ---
#     for filename, file_vector in pictogram_index.items():
#         similarity = cosine_similarity(word_doc.vector, file_vector)

#         if similarity > highest_similarity:
#             highest_similarity = similarity
#             best_match_file = filename
#     # -----------------------------------------------

#     if highest_similarity > similarity_threshold:
#         print(f"Match for '{word}': '{best_match_file}' (Similarity: {highest_similarity:.2f})")
#         return os.path.join(PICTO_DIR, best_match_file)
#     else:
#         print(f"🤷 No confident match for '{word}' (Best was '{best_match_file}' with score: {highest_similarity:.2f})")
#         return None

# # --- 3. CORE LOGIC FUNCTIONS ---

# def contains_negation(sentence):
#     """Reliably detects negation using grammatical structure."""
#     doc = nlp(sentence.lower())
#     for token in doc:
#         if token.dep_ == 'neg':
#             print(f"✅ Negation detected: '{token.text}'")
#             return True
#     return False

# def extract_content_words(sentence):
#     """Extracts the most meaningful words from a sentence."""
#     doc = nlp(sentence)
#     words = [token.lemma_.lower() for token in doc if token.pos_ in ["NOUN", "VERB", "ADJ"] and not token.is_stop]
#     print("Extracted content words:", words)
#     return words

# def display_pictograms(paths, add_cross=False):
#     """Generates and displays the final combined image."""
#     valid_paths = [p for p in paths if p is not None]
#     if not valid_paths and not add_cross:
#         print("No pictograms found to display.")
#         return
#     images = [Image.open(p).convert("RGBA") for p in valid_paths]
#     if add_cross:
#         x_path = os.path.join(PICTO_DIR, "x.webp")
#         if os.path.exists(x_path):
#             x_img = Image.open(x_path).convert("RGBA")
#             target_height = max(img.height for img in images) if images else 100
#             ratio = target_height / float(x_img.height)
#             target_width = int(float(x_img.width) * ratio)
#             x_img = x_img.resize((target_width, target_height))
#             images.insert(0, x_img)
#             print("✅ Added negation symbol to the image sequence.")
#         else:
#             print(f"❌ ERROR: Negation symbol 'x.webp' NOT FOUND in '{PICTO_DIR}'.")
#     if not images: return
#     widths, heights = zip(*(img.size for img in images))
#     total_width, max_height = sum(widths), max(heights)
#     combined = Image.new("RGBA", (total_width, max_height), (255, 255, 255, 255))
#     x_offset = 0
#     for img in images:
#         combined.paste(img, (x_offset, 0), img)
#         x_offset += img.width
#     output_path = "output.png"
#     combined.convert("RGB").save(output_path)
#     print(f"🖼️ Saved final image to {output_path}")
#     os.startfile(output_path)

# # --- 4. MAIN EXECUTION ---

# if __name__ == "__main__":
#     picto_index = build_pictogram_index(PICTO_DIR)
#     sentence = "I do not want to ride my bicycle tomorrow"
#     print(f"\nProcessing sentence: '{sentence}'")
#     negation_found = contains_negation(sentence)
#     content_words = extract_content_words(sentence)
#     pictogram_paths = [find_best_pictogram(word, picto_index) for word in content_words]
#     display_pictograms(pictogram_paths, add_cross=negation_found)




# import spacy
# import os
# import re
# from PIL import Image
# import numpy as np

# # --- 1. SETUP ---

# try:
#     nlp = spacy.load("en_core_web_md")
# except OSError:
#     print("❌ Model 'en_core_web_md' not found.")
#     print("👉 Please run 'python -m spacy download en_core_web_md' in your terminal.")
#     exit()

# # --- YOUR SUGGESTION IMPLEMENTED HERE ---
# # A custom set of abstract or unhelpful words to ignore.
# # You can add any other problematic words to this list!
# CUSTOM_STOP_WORDS = {"want", "need", "like", "to", "go", "get", "make","ride"}

# # Define paths
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# PICTO_DIR = os.path.join(BASE_DIR, 'sclera_symbols')

# # --- 2. HELPER FUNCTIONS for SEMANTIC SEARCH ---

# def clean_filename_to_words(filename):
#     name = os.path.splitext(filename)[0]
#     name = re.sub(r'[_-]', ' ', name)
#     name = re.sub(r'\d+', '', name).strip()
#     return name

# def build_pictogram_index(directory):
#     print("🧠 Building pictogram index... (this may take a moment on first run)")
#     if not os.path.isdir(directory):
#         print(f"❌ ERROR: Pictogram directory not found at {directory}")
#         return {}
#     index = {}
#     filenames = [f for f in os.listdir(directory) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
#     clean_texts = [clean_filename_to_words(f) for f in filenames]
#     for filename, doc in zip(filenames, nlp.pipe(clean_texts)):
#         # Check if any token in the filename is OOV
#         if doc and doc.has_vector and doc.vector_norm and not any(token.is_oov for token in doc):
#             index[filename] = doc.vector
#     print(f"✅ Index built with {len(index)} known pictograms.")
#     return index

# def cosine_similarity(vec1, vec2):
#     dot_product = np.dot(vec1, vec2)
#     norm_vec1 = np.linalg.norm(vec1)
#     norm_vec2 = np.linalg.norm(vec2)
#     if norm_vec1 == 0 or norm_vec2 == 0:
#         return 0.0
#     return dot_product / (norm_vec1 * norm_vec2)

# def find_best_pictogram(word, pictogram_index, similarity_threshold=0.65): # Threshold increased slightly
#     word_doc = nlp(word)
#     # Check if the word itself is OOV
#     if not word_doc.has_vector or not word_doc.vector_norm or word_doc[0].is_oov:
#         print(f"🤷 Word '{word}' is Out-of-Vocabulary. Ignoring.")
#         return None
#     best_match_file = None
#     highest_similarity = -1
#     for filename, file_vector in pictogram_index.items():
#         similarity = cosine_similarity(word_doc.vector, file_vector)
#         if similarity > highest_similarity:
#             highest_similarity = similarity
#             best_match_file = filename
#     if highest_similarity > similarity_threshold:
#         print(f"Match for '{word}': '{best_match_file}' (Similarity: {highest_similarity:.2f})")
#         return os.path.join(PICTO_DIR, best_match_file)
#     else:
#         # This message is now more helpful
#         print(f"🤷 No confident match for '{word}' (Best was '{best_match_file}' with score: {highest_similarity:.2f})")
#         return None

# # --- 3. CORE LOGIC FUNCTIONS ---

# def contains_negation(sentence):
#     doc = nlp(sentence.lower())
#     for token in doc:
#         if token.dep_ == 'neg':
#             print(f"✅ Negation detected: '{token.text}'")
#             return True
#     return False

# def extract_content_words(sentence):
#     """
#     Extracts meaningful words and now filters using your custom stop word list.
#     """
#     doc = nlp(sentence)
#     words = [
#         token.lemma_.lower()
#         for token in doc
#         # The new condition checks our custom list
#         if token.pos_ in ["NOUN", "VERB", "ADJ"] and not token.is_stop and token.lemma_.lower() not in CUSTOM_STOP_WORDS
#     ]
#     print("Filtered content words:", words)
#     return words

# def display_pictograms(paths, add_cross=False):
#     # This function is correct and does not need changes.
#     valid_paths = [p for p in paths if p is not None]
#     if not valid_paths and not add_cross:
#         print("No pictograms found to display.")
#         return
#     images = [Image.open(p).convert("RGBA") for p in valid_paths]
#     if add_cross:
#         x_path = os.path.join(PICTO_DIR, "x.webp")
#         if os.path.exists(x_path):
#             x_img = Image.open(x_path).convert("RGBA")
#             target_height = max(img.height for img in images) if images else 100
#             ratio = target_height / float(x_img.height)
#             target_width = int(float(x_img.width) * ratio)
#             x_img = x_img.resize((target_width, target_height))
#             images.insert(0, x_img)
#             print("✅ Added negation symbol to the image sequence.")
#         else:
#             print(f"❌ ERROR: Negation symbol 'x.webp' NOT FOUND in '{PICTO_DIR}'.")
#     if not images: return
#     widths, heights = zip(*(img.size for img in images))
#     total_width, max_height = sum(widths), max(heights)
#     combined = Image.new("RGBA", (total_width, max_height), (255, 255, 255, 255))
#     x_offset = 0
#     for img in images:
#         combined.paste(img, (x_offset, 0), img)
#         x_offset += img.width
#     output_path = "output.png"
#     combined.convert("RGB").save(output_path)
#     print(f"🖼️ Saved final image to {output_path}")
#     os.startfile(output_path)

# # --- 4. MAIN EXECUTION ---

# if __name__ == "__main__":
#     picto_index = build_pictogram_index(PICTO_DIR)
#     # sentence = "I do not want to ride my bicycle tomorrow"
#     sentence="It rained yesterday"
#     print(f"\nProcessing sentence: '{sentence}'")
#     negation_found = contains_negation(sentence)
#     content_words = extract_content_words(sentence)
#     pictogram_paths = [find_best_pictogram(word, picto_index) for word in content_words]
#     display_pictograms(pictogram_paths, add_cross=negation_found)



import spacy
import os
import re
from PIL import Image
import numpy as np

# --- 1. SETUP ---

try:
    nlp = spacy.load("en_core_web_md")
except OSError:
    print("❌ Model 'en_core_web_md' not found.")
    print("👉 Please run 'python -m spacy download en_core_web_md' in your terminal.")
    exit()

# --- THE FIX IS APPLIED HERE ---

# 1. These words are REMOVED from the stop list to allow mapping
CUSTOM_STOP_WORDS = {"want", "need", "like", "to", "go", "get", "make", "ride","play"}

# 2. We create a PRIORITY_MAP for direct, guaranteed matches
PRIORITY_MAP = {
    "football":"football.png",
    "today": "today.png",
    "yesterday": "yesterday.png",
    "tomorrow": "tomorrow.png"
}

# Define paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PICTO_DIR = os.path.join(BASE_DIR, 'sclera_symbols')

# --- 2. HELPER FUNCTIONS ---

def clean_filename_to_words(filename):
    name = os.path.splitext(filename)[0]; name = re.sub(r'[_-]', ' ', name); name = re.sub(r'\d+', '', name).strip(); return name

def build_pictogram_index(directory):
    print("🧠 Building pictogram index... (this may take a moment on first run)")
    if not os.path.isdir(directory): print(f"❌ ERROR: Pictogram directory not found at {directory}"); return {}
    index = {}
    filenames = [f for f in os.listdir(directory) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
    clean_texts = [clean_filename_to_words(f) for f in filenames]
    for filename, doc in zip(filenames, nlp.pipe(clean_texts)):
        if doc and doc.has_vector and doc.vector_norm and not any(token.is_oov for token in doc): index[filename] = doc.vector
    print(f"✅ Index built with {len(index)} known pictograms."); return index

def cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2); norm_vec1 = np.linalg.norm(vec1); norm_vec2 = np.linalg.norm(vec2)
    if norm_vec1 == 0 or norm_vec2 == 0: return 0.0
    return dot_product / (norm_vec1 * norm_vec2)

def find_best_pictogram(word, pictogram_index, similarity_threshold=0.65):
    word_doc = nlp(word)
    if not word_doc.has_vector or not word_doc.vector_norm or word_doc[0].is_oov:
        print(f"🤷 Word '{word}' is Out-of-Vocabulary. Ignoring."); return None
    best_match_file = None; highest_similarity = -1
    for filename, file_vector in pictogram_index.items():
        similarity = cosine_similarity(word_doc.vector, file_vector)
        if similarity > highest_similarity: highest_similarity = similarity; best_match_file = filename
    if highest_similarity > similarity_threshold:
        print(f"Match for '{word}': '{best_match_file}' (Similarity: {highest_similarity:.2f})")
        return os.path.join(PICTO_DIR, best_match_file)
    else:
        print(f"🤷 No confident match for '{word}' (Best was '{best_match_file}' with score: {highest_similarity:.2f})")
        return None

# --- 3. CORE LOGIC FUNCTIONS ---

def contains_negation(sentence):
    doc = nlp(sentence.lower())
    for token in doc:
        if token.dep_ == 'neg': print(f"✅ Negation detected: '{token.text}'"); return True
    return False

def extract_content_words(sentence):
    doc = nlp(sentence)
    words = [token.lemma_.lower() for token in doc if token.pos_ in ["NOUN", "VERB", "ADJ"] and not token.is_stop and token.lemma_.lower() not in CUSTOM_STOP_WORDS]
    print("Filtered content words:", words); return words

def display_pictograms(paths, add_cross=False):
    valid_paths = [p for p in paths if p is not None]
    if not valid_paths and not add_cross: print("No pictograms found to display."); return
    images = [Image.open(p).convert("RGBA") for p in valid_paths]
    if add_cross:
        x_path = os.path.join(PICTO_DIR, "x.webp")
        if os.path.exists(x_path):
            x_img = Image.open(x_path).convert("RGBA"); target_height = max(img.height for img in images) if images else 100
            ratio = target_height / float(x_img.height); target_width = int(float(x_img.width) * ratio)
            x_img = x_img.resize((target_width, target_height)); images.insert(0, x_img)
            print("✅ Added negation symbol to the image sequence.")
        else: print(f"❌ ERROR: Negation symbol 'x.webp' NOT FOUND in '{PICTO_DIR}'.")
    if not images: return
    widths, heights = zip(*(img.size for img in images)); total_width, max_height = sum(widths), max(heights)
    combined = Image.new("RGBA", (total_width, max_height), (255, 255, 255, 255)); x_offset = 0
    for img in images: combined.paste(img, (x_offset, 0), img); x_offset += img.width
    output_path = "output.png"; combined.convert("RGB").save(output_path)
    print(f"🖼️ Saved final image to {output_path}"); os.startfile(output_path)

# --- 4. MAIN EXECUTION ---

if __name__ == "__main__":
    picto_index = build_pictogram_index(PICTO_DIR)
    # sentence = "It rained yesterday"
    # sentence="The hospital is closed tomorrow"
    # sentence="I dont want to go to hospital tomorrow"
    # sentence="I dont have a job"
    # sentence="I like to play cricket"
    sentence="I am having job interview tomorrow"
    print(f"\nProcessing sentence: '{sentence}'")
    negation_found = contains_negation(sentence)
    content_words = extract_content_words(sentence)

    # --- 3. UPDATED LOGIC TO USE THE HYBRID APPROACH ---
    pictogram_paths = []
    for word in content_words:
        # First, check our reliable priority map
        if word in PRIORITY_MAP:
            filename = PRIORITY_MAP[word]
            path = os.path.join(PICTO_DIR, filename)
            if os.path.exists(path):
                print(f"Match for '{word}': '{filename}' (from Priority Map)")
                pictogram_paths.append(path)
            else:
                print(f"🤷 Priority map file not found: {filename}")
                pictogram_paths.append(None)
        # If not a priority word, use the powerful semantic search
        else:
            path = find_best_pictogram(word, picto_index)
            pictogram_paths.append(path)

    display_pictograms(pictogram_paths, add_cross=negation_found)