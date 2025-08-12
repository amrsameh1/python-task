# i dont love this tasks 

from PIL import Image  #install first

def modify_image(input_path, output_path):
    """
    Loads an image, sets the left quarter to black, and saves the modified image.
    
    Args:
        input_path (str): Path to the input image file
        output_path (str): Path to save the modified image
    """
    try:
        # Open the image file
        with Image.open(input_path) as img:   # with open file and close 
            # Convert to RGB if not already (handles PNG transparency, etc.)
            img = img.convert('RGB')
            
            # Get image dimensions
            width, height = img.size
            
            # Calculate left quarter width
            left_quarter = width // 4
            
            # Create a black image for the left quarter
            black_quarter = Image.new('RGB', (left_quarter, height), (0, 0, 0))
            
            # Crop the right three quarters of the original image
            right_three_quarters = img.crop((left_quarter, 0, width, height))
            
            # Create a new image by pasting the black quarter and original right part
            modified_img = Image.new('RGB', (width, height))
            modified_img.paste(black_quarter, (0, 0))
            modified_img.paste(right_three_quarters, (left_quarter, 0))
            
            # Save the modified image
            modified_img.save(output_path)
            print(f"Image successfully modified and saved to {output_path}")
            
    except FileNotFoundError:
        print(f"Error: The file {input_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

# Example usage
input_image = "input.jpg"  # Replace with your image path
output_image = "output.jpg"  # Replace with desired output path
modify_image(input_image, output_image)
