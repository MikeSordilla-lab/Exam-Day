import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# --- Configuration ---
# Path to the image file you want to analyze.
# IMPORTANT: Replace 'path/to/your/image.jpg' with the actual path to your image file.
# Example: 'my_images/cat.jpg' or 'C:/Users/YourUser/Pictures/dog.png'
IMAGE_PATH = 'path/to/your/image.jpg'

# Path to the MediaPipe image classifier model (.tflite file).
# You can download a suitable model from MediaPipe's official site, for example:
# https://developers.google.com/mediapipe/solutions/vision/image_classifier/index#models
# For a general-purpose model, try 'mobilenet_v2_1.0_224_quant.tflite' or similar.
# Make sure this file is in the same directory as your script, or provide its full path.
MODEL_PATH = 'efficientnet_lite0_int8_224_classifier.tflite' # Example model

# --- Main Recognition Logic ---
def recognize_image_mediapipe(image_path: str, model_path: str):
    """
    Performs image recognition on a given image using a MediaPipe ImageClassifier model.

    Args:
        image_path (str): The file path to the input image.
        model_path (str): The file path to the MediaPipe image classifier model (.tflite).
    """
    try:
        # Step 1: Create an ImageClassifier object.
        # This configures the model with the specified path.
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.ImageClassifierOptions(base_options=base_options)
        classifier = vision.ImageClassifier.create_from_options(options)

        # Step 2: Load the input image.
        # OpenCV is used to load the image.
        # mp.Image expects the image in RGB format, so convert if necessary.
        image_bgr = cv2.imread(image_path)
        if image_bgr is None:
            print(f"Error: Could not load image from {image_path}. Please check the path.")
            return

        image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)

        # Step 3: Perform image classification on the input image.
        # The classify method returns a ClassificationResult object.
        print(f"\nAnalyzing image: {image_path} with model: {model_path}...")
        classification_result = classifier.classify(mp_image)

        # Step 4: Process the classification result.
        # The result contains a list of classifications, typically one for each head of the model.
        # Each classification contains a list of categories (e.g., labels and scores).
        if classification_result.classifications:
            print("\n--- Recognition Results ---")
            for classification_head in classification_result.classifications:
                print(f"  Classification Head (display name: {classification_head.head_name or 'N/A'}):")
                if classification_head.categories:
                    # Sort categories by score in descending order for better readability
                    sorted_categories = sorted(classification_head.categories, key=lambda c: c.score, reverse=True)
                    for category in sorted_categories:
                        print(f"    Category: {category.category_name} (Score: {category.score:.4f})")
                else:
                    print("    No categories detected for this head.")
        else:
            print("No classifications found for the image.")

    except FileNotFoundError:
        print(f"Error: Model file not found at {model_path}. Please download the model and ensure the path is correct.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# --- Execute the recognition ---
if __name__ == "__main__":
    # Ensure you have installed the necessary libraries:
    # pip install opencv-python mediapipe

    # Call the recognition function with your image and model paths
    recognize_image_mediapipe(IMAGE_PATH, MODEL_PATH)

    print("\nScript finished.")
