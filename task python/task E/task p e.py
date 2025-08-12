import re   # contain RE.sub(النمط , الاستبدال , الادخال )

def decode_matrix_script():
    # Read the matrix dimensions
    n, m = map(int, input().split())
    
    # Read the matrix rows
    matrix = []
    for _ in range(n):
        row = input().strip()
        matrix.append(row)
    
    # Read columns top to bottom, left to right
    encoded = []
    for col in range(m):
        for row in range(n):
            encoded.append(matrix[row][col])
    encoded = ''.join(encoded)   # to collect all letters 
    
    # Replace symbols between alphanumerics with space
    decoded = re.sub(r'([A-Za-z0-9])([^A-Za-z0-9]+)([A-Za-z0-9])', r'\1 \3', encoded)  #to replace symbol with space
    
    print(decoded)

# Run the function
decode_matrix_script()
